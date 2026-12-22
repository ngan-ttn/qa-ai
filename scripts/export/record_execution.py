"""Record test execution results as new rows of `## Execution History` in a canonical Test-Cases.md.

A test case that already has a BUG ID keeps it: when a new result does not name a BUG ID, the BUG ID(s) of the
previous latest row of that test case are copied, and a BUG ID given in the result is added to them. A BUG ID is
never removed, so a retest that passes after the fix still points to the ticket. Every BUG ID that is not yet in
`## Bug Tracking` gets an empty row there; run sync_bugs.py to fill its type, priority, and status from Jira.

The Markdown test case file is the source of truth and keeps every run: rows are only appended, never changed.
The section is created at the end of the file when it does not exist yet. A row holds the execution date
(mm/dd/yyyy), the Test Case ID, the status, the build / environment, the BUG ID, and a note.

When a `Test-Cases.xlsx` already exists next to the Markdown file, it is exported again so that its Status,
Execution Date, BUG ID, and Note columns show the latest row of each test case (use --no-export to skip this).

Results file: a JSON array of {"id": "TC-001", "status": "PASS|FAIL|NOT RUN|PENDING", "note": "...",
"bug_id": "optional", "environment": "optional, overrides --environment"}. The array may be wrapped in other text
(for example a tool output with a ```json block); the first array found is used.

Usage:
    python scripts/export/record_execution.py <Test-Cases.md> <results.json> [more results files] \
        --environment "Chrome 159, build 1.1.0" [--date mm/dd/yyyy] [--no-export]
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import datetime
from pathlib import Path

EXPORT_DIR = Path(__file__).resolve().parent
if str(EXPORT_DIR) not in sys.path:
    sys.path.insert(0, str(EXPORT_DIR))
from parse_testcases import (  # noqa: E402
    BUG_TRACKING_HEADERS,
    BUG_TRACKING_HEADING,
    EXECUTION_HEADERS,
    EXECUTION_HEADING,
    EXECUTION_STATUSES,
    latest_executions,
    parse,
    parse_execution_date,
    split_bug_ids,
)


def load_results(paths: list[Path]) -> list[dict[str, str]]:
    results: list[dict[str, str]] = []
    for path in paths:
        text = path.read_text(encoding="utf-8-sig")
        start, end = text.find("["), text.rfind("]")
        if start < 0 or end < start:
            raise SystemExit(f"ERROR {path}: no JSON array found")
        results.extend(json.loads(text[start:end + 1]))
    return results


def cell(value: object) -> str:
    """One Markdown table cell: no pipes, no line breaks."""
    text = "" if value is None else str(value).strip()
    text = re.sub(r"\s*\r?\n\s*", "<br>", text)
    return text.replace("|", "\\|")


def build_rows(
    results: list[dict[str, str]], date: str, environment: str, known_ids: set[str], previous: dict[str, dict[str, str]],
) -> tuple[list[str], list[str]]:
    """Return the Markdown rows and every BUG ID they carry (inherited ones included)."""
    rows: list[str] = []
    bug_ids: list[str] = []
    for item in results:
        tc_id = str(item["id"]).strip()
        status = str(item["status"]).strip().upper()
        if tc_id not in known_ids:
            raise SystemExit(f"ERROR unknown Test Case ID: {tc_id}")
        if status not in EXECUTION_STATUSES:
            raise SystemExit(f"ERROR invalid status for {tc_id}: {item['status']!r}")
        env = str(item.get("environment") or environment).strip()
        # A BUG ID already linked to the test case is kept; a new one is added to it.
        linked = split_bug_ids(previous.get(tc_id, {}).get("bug_id", ""))
        for bug in split_bug_ids(str(item.get("bug_id", ""))):
            if bug.upper() not in (b.upper() for b in linked):
                linked.append(bug)
        bug_ids.extend(linked)
        cells = [date, tc_id, status, env, "; ".join(linked), str(item.get("note", "")).strip()]
        rows.append("| " + " | ".join(cell(value) for value in cells) + " |")
    return rows, bug_ids


def ensure_bug_rows(text: str, bug_ids: list[str], known: set[str]) -> tuple[str, list[str]]:
    """Add an empty `## Bug Tracking` row for every BUG ID that has none yet."""
    added: list[str] = []
    for bug in bug_ids:
        if bug.upper() not in known and bug.upper() not in (a.upper() for a in added):
            added.append(bug)
    if not added:
        return text, added
    rows = [f"| {bug} | | | | | | |" for bug in added]
    return append_rows(text, rows, BUG_TRACKING_HEADING, BUG_TRACKING_HEADERS), added


def append_rows(text: str, rows: list[str], heading_text: str = EXECUTION_HEADING, headers: list[str] = EXECUTION_HEADERS) -> str:
    lines = text.rstrip("\n").split("\n")
    heading = next((i for i, line in enumerate(lines) if line.strip() == heading_text), None)
    if heading is None:
        header = "| " + " | ".join(headers) + " |"
        separator = "|" + "|".join("---" for _ in headers) + "|"
        block = ["", heading_text, "", header, separator, *rows]
        return "\n".join(lines + block) + "\n"
    # Insert after the last row of the table that belongs to the section.
    index = heading + 1
    while index < len(lines) and not lines[index].strip().startswith("|"):
        index += 1
    while index < len(lines) and lines[index].strip().startswith("|"):
        index += 1
    lines[index:index] = rows
    return "\n".join(lines) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("testcases", type=Path, help="canonical Test-Cases.md")
    ap.add_argument("results", type=Path, nargs="+")
    ap.add_argument("--environment", default="", help="Build / Environment for every row, for example 'Chrome 159, build 1.1.0'")
    ap.add_argument("--date", default="", help="Execution Date as mm/dd/yyyy; default is today")
    ap.add_argument("--no-export", action="store_true", help="do not export Test-Cases.xlsx again")
    args = ap.parse_args()

    date = args.date or datetime.now().strftime("%m/%d/%Y")
    try:
        parse_execution_date(date)
        model = parse(args.testcases)  # also proves the file is canonical before it is changed
        known = {record["test_case_id"] for record in model["records"]}
        rows, bug_ids = build_rows(
            load_results(args.results), date, args.environment, known, latest_executions(model["executions"]),
        )
    except (ValueError, KeyError) as exc:
        print(f"ERROR {exc}")
        return 1
    if not rows:
        print("ERROR no results to record")
        return 1

    original = args.testcases.read_text(encoding="utf-8")
    changed = append_rows(original, rows)
    changed, added = ensure_bug_rows(changed, bug_ids, {item["bug_id"].upper() for item in model["bugs"]})
    args.testcases.write_text(changed, encoding="utf-8")
    try:
        parse(args.testcases)  # the changed file must still parse
    except ValueError as exc:
        args.testcases.write_text(original, encoding="utf-8")
        print(f"ERROR the changed file did not parse, so it was restored: {exc}")
        return 1
    print(f"Recorded {len(rows)} result(s) dated {date} in {args.testcases}")
    if added:
        print(f"NOTE added empty Bug Tracking row(s) for {', '.join(added)}; run sync_bugs.py to fill type, priority, and status from Jira")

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
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
