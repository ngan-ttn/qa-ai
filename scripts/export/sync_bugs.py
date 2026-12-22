"""Sync the `## Bug Tracking` section of a canonical Test-Cases.md with the tickets on Jira.

Every BUG ID used in `## Execution History` (a Bug, Task, Story, or any other ticket linked to a failed, blocked,
or pending test case) gets one row in `## Bug Tracking`: ticket type, QA-AI priority, QA-AI status, the Jira
status as written on Jira, the date of the last change (mm/dd/yyyy), and a note. Rows are never deleted, and a
BUG ID stays linked after the ticket is fixed. The note column is kept as written.

Jira is only read (no --yes is needed); credentials come from tools/jira-client (see its README).

Mapping to the QA-AI values (the workbook and the dashboard use these):
- Jira status -> Bug Status: To Do, Waiting to Confirm, Reopened -> Open; In Progress, In Review -> In Progress;
  Ready to Test -> Ready to Test; Done -> Done. The raw Jira status is kept in `Jira Status`. A Jira status that is not
  in this table leaves Bug Status empty and is reported, so nothing is guessed. Edit JIRA_STATUS_MAP for another project.
- Jira priority -> Bug Priority: Highest -> Critical, High -> High, Medium -> Medium, Low and Lowest -> Low.

When Test-Cases.xlsx exists next to the Markdown file it is exported again (use --no-export to skip).

Usage:
    python scripts/export/sync_bugs.py <Test-Cases.md> [--date mm/dd/yyyy] [--no-export]
"""
from __future__ import annotations

import argparse
import importlib.util
import sys
from datetime import datetime
from pathlib import Path

EXPORT_DIR = Path(__file__).resolve().parent
ROOT = EXPORT_DIR.parents[1]
if str(EXPORT_DIR) not in sys.path:
    sys.path.insert(0, str(EXPORT_DIR))

from parse_testcases import (  # noqa: E402
    BUG_TRACKING_HEADERS,
    BUG_TRACKING_HEADING,
    BUG_TRACKING_KEYS,
    parse,
    parse_execution_date,
    split_bug_ids,
)
from record_execution import cell  # noqa: E402

JIRA_STATUS_MAP = {
    "to do": "Open",
    "waiting to confirm": "Open",
    "reopened": "Open",
    "in progress": "In Progress",
    "in review": "In Progress",
    "ready to test": "Ready to Test",
    "done": "Done",
}
JIRA_PRIORITY_MAP = {"highest": "Critical", "high": "High", "medium": "Medium", "low": "Low", "lowest": "Low"}


def load_jira():
    spec = importlib.util.spec_from_file_location("qa_ai_jira", ROOT / "tools" / "jira-client" / "jira.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.load_env()
    return module


def fetch_ticket(jira, key: str) -> dict[str, str]:
    issue = jira.request("GET", f"/rest/api/3/issue/{key}?fields=issuetype,status,priority")
    fields = issue.get("fields", {})
    return {
        "type": (fields.get("issuetype") or {}).get("name", ""),
        "jira_status": (fields.get("status") or {}).get("name", ""),
        "jira_priority": (fields.get("priority") or {}).get("name", ""),
    }


def render(rows: list[dict[str, str]]) -> list[str]:
    lines = ["| " + " | ".join(BUG_TRACKING_HEADERS) + " |", "|" + "|".join("---" for _ in BUG_TRACKING_HEADERS) + "|"]
    for row in rows:
        lines.append("| " + " | ".join(cell(row[key]) for key in BUG_TRACKING_KEYS) + " |")
    return lines


def replace_section(text: str, rows: list[dict[str, str]]) -> str:
    lines = text.rstrip("\n").split("\n")
    table = render(rows)
    start = next((i for i, line in enumerate(lines) if line.strip() == BUG_TRACKING_HEADING), None)
    if start is None:
        return "\n".join(lines + ["", BUG_TRACKING_HEADING, "", *table]) + "\n"
    first = start + 1
    while first < len(lines) and not lines[first].strip().startswith("|"):
        first += 1
    last = first
    while last < len(lines) and lines[last].strip().startswith("|"):
        last += 1
    lines[first:last] = table
    return "\n".join(lines) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("testcases", type=Path, help="canonical Test-Cases.md")
    ap.add_argument("--date", default="", help="Updated date as mm/dd/yyyy; default is today")
    ap.add_argument("--no-export", action="store_true", help="do not export Test-Cases.xlsx again")
    args = ap.parse_args()

    today = args.date or datetime.now().strftime("%m/%d/%Y")
    try:
        parse_execution_date(today)
        model = parse(args.testcases, check_bug_links=False)  # a BUG ID without a row is what this script adds
    except ValueError as exc:
        print(f"ERROR {exc}")
        return 1

    existing = {item["bug_id"].upper(): dict(item) for item in model["bugs"]}
    order = [item["bug_id"] for item in model["bugs"]]
    for run in model["executions"]:
        for bug in split_bug_ids(run["bug_id"]):
            if bug.upper() not in existing:
                existing[bug.upper()] = {key: "" for key in BUG_TRACKING_KEYS} | {"bug_id": bug}
                order.append(bug)
    if not order:
        print("No BUG ID in Execution History; nothing to sync")
        return 0

    try:
        jira = load_jira()
    except Exception as exc:  # unreadable credentials or module
        print(f"ERROR cannot load the Jira client: {exc}")
        return 1

    failed: list[str] = []
    unmapped: list[str] = []
    changes: list[str] = []
    rows: list[dict[str, str]] = []
    for bug in order:
        row = existing[bug.upper()]
        before = (row["type"], row["bug_priority"], row["bug_status"], row["jira_status"])
        try:
            ticket = fetch_ticket(jira, bug)
        except Exception as exc:
            failed.append(f"{bug}: {exc}")
            rows.append(row)
            continue
        row["type"] = ticket["type"]
        row["jira_status"] = ticket["jira_status"]
        status = JIRA_STATUS_MAP.get(ticket["jira_status"].strip().lower(), "")
        priority = JIRA_PRIORITY_MAP.get(ticket["jira_priority"].strip().lower(), "")
        if not status:
            unmapped.append(f"{bug}: Jira status {ticket['jira_status']!r}")
        if not priority:
            unmapped.append(f"{bug}: Jira priority {ticket['jira_priority']!r}")
        row["bug_status"], row["bug_priority"] = status, priority
        if before != (row["type"], row["bug_priority"], row["bug_status"], row["jira_status"]):
            row["updated"] = today
            changes.append(f"{bug}: {ticket['type']}, {priority or '-'}, {status or '-'} (Jira: {ticket['jira_status']})")
        rows.append(row)

    original = args.testcases.read_text(encoding="utf-8")
    args.testcases.write_text(replace_section(original, rows), encoding="utf-8")
    try:
        parse(args.testcases)
    except ValueError as exc:
        args.testcases.write_text(original, encoding="utf-8")
        print(f"ERROR the changed file did not parse, so it was restored: {exc}")
        return 1

    print(f"Synced {len(rows) - len(failed)} of {len(rows)} ticket(s) in {args.testcases}")
    for line in changes:
        print(f"  changed {line}")
    for line in unmapped:
        print(f"WARNING not mapped, field left empty: {line}")
    for line in failed:
        print(f"WARNING could not read {line}")

    workbook = args.testcases.with_suffix(".xlsx")
    if workbook.is_file() and not args.no_export:
        from export_artifact import export

        try:
            export(args.testcases, "test-cases", "xlsx", workbook, "generic")
        except PermissionError:
            print(f"WARNING {workbook} could not be written (it is probably open in Excel). The Markdown file is updated; close the workbook and export again")
            return 2
    elif workbook.is_file():
        print(f"NOTE {workbook} is now stale; export the Markdown file again")
    return 2 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
