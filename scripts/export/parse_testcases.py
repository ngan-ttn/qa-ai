"""Parse canonical QA-AI Test-Cases.md into a normalized export model."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HEADERS = [
    "Test Case ID", "Module / Function", "Scenario ID", "Test Case Title",
    "Preconditions / Setup", "Test Steps", "Test Data", "Expected Result",
    "Priority", "Traceability",
]
FIELD_MAP = {
    "Test Case ID": "test_case_id",
    "Module / Function": "module_function",
    "Scenario ID": "scenario_id",
    "Test Case Title": "title",
    "Preconditions / Setup": "preconditions_setup",
    "Test Steps": "steps",
    "Test Data": "test_data",
    "Expected Result": "expected_result",
    "Priority": "priority",
    "Traceability": "traceability",
}


EXECUTION_HEADING = "## Execution History"
EXECUTION_HEADERS = ["Execution Date", "Test Case ID", "Status", "Build / Environment", "BUG ID", "Note"]
EXECUTION_KEYS = ["execution_date", "test_case_id", "status", "build_environment", "bug_id", "note"]
EXECUTION_STATUSES = ["PASS", "FAIL", "NOT RUN", "PENDING"]
EXECUTION_DATE_FORMAT = "%m/%d/%Y"  # mm/dd/yyyy


def parse_execution_date(value: str) -> datetime:
    """Parse a strict mm/dd/yyyy date (two-digit month and day, four-digit year)."""
    if not re.fullmatch(r"\d{2}/\d{2}/\d{4}", value):
        raise ValueError(f"invalid Execution Date {value!r}; expected mm/dd/yyyy")
    try:
        return datetime.strptime(value, EXECUTION_DATE_FORMAT)
    except ValueError as exc:
        raise ValueError(f"invalid Execution Date {value!r}; expected a real date as mm/dd/yyyy") from exc


def latest_executions(executions: list[dict[str, str]]) -> dict[str, dict[str, str]]:
    """Latest execution per Test Case ID: newest date wins; for the same date the later row wins."""
    latest: dict[str, tuple[datetime, int, dict[str, str]]] = {}
    for order, item in enumerate(executions):
        key = (parse_execution_date(item["execution_date"]), order)
        current = latest.get(item["test_case_id"])
        if current is None or key >= (current[0], current[1]):
            latest[item["test_case_id"]] = (key[0], key[1], item)
    return {tc: entry[2] for tc, entry in latest.items()}


BUG_TRACKING_HEADING = "## Bug Tracking"
BUG_TRACKING_HEADERS = ["Bug ID", "Type", "Bug Priority", "Bug Status", "Jira Status", "Updated", "Note"]
BUG_TRACKING_KEYS = ["bug_id", "type", "bug_priority", "bug_status", "jira_status", "updated", "note"]
BUG_PRIORITIES = ["Critical", "High", "Medium", "Low"]
BUG_STATUSES = ["Open", "In Progress", "Ready to Test", "Done"]


def split_bug_ids(text: str) -> list[str]:
    """Distinct ticket IDs of a BUG ID cell. One cell may hold several IDs separated by ; , or spaces."""
    found: list[str] = []
    for token in re.split(r"[;,\s]+", text or ""):
        token = token.strip()
        if token and token.upper() not in (item.upper() for item in found):
            found.append(token)
    return found


def parse_bug_tracking(text: str) -> list[dict[str, str]]:
    """Parse the optional `## Bug Tracking` table (one row per linked ticket). Returns [] when absent."""
    if not any(line.strip() == BUG_TRACKING_HEADING for line in text.splitlines()):
        return []
    headers, rows = find_table_after_heading(text, BUG_TRACKING_HEADING)
    if headers != BUG_TRACKING_HEADERS:
        raise ValueError(f"noncanonical Bug Tracking headers/order: {headers}")
    records: list[dict[str, str]] = []
    seen: set[str] = set()
    for row in rows:
        record = {key: row[header].strip() for header, key in zip(BUG_TRACKING_HEADERS, BUG_TRACKING_KEYS)}
        bug_id = record["bug_id"]
        if not re.fullmatch(r"[A-Za-z][A-Za-z0-9]*-\d+", bug_id):
            raise ValueError(f"invalid Bug ID in Bug Tracking: {bug_id!r}")
        if bug_id.upper() in seen:
            raise ValueError(f"duplicate Bug ID in Bug Tracking: {bug_id}")
        seen.add(bug_id.upper())
        if record["bug_priority"] and record["bug_priority"] not in BUG_PRIORITIES:
            raise ValueError(f"invalid Bug Priority for {bug_id}: {record['bug_priority']!r}; expected {BUG_PRIORITIES}")
        if record["bug_status"] and record["bug_status"] not in BUG_STATUSES:
            raise ValueError(f"invalid Bug Status for {bug_id}: {record['bug_status']!r}; expected {BUG_STATUSES}")
        if record["updated"]:
            parse_execution_date(record["updated"])
        records.append(record)
    return records


def operational_values(latest: dict[str, str] | None, bugs: list[dict[str, str]] | None = None) -> list[str]:
    """Values of the export columns Status, Execution Date, BUG ID, Bug Priority, Bug Status, Note.

    Bug Priority and Bug Status come from the `## Bug Tracking` rows of the BUG IDs of the latest run. When a test
    case has several BUG IDs the values are listed in the same order, separated by `; ` (`-` for a missing value).
    The report and the dashboard do not read these cells for counting: they count each ticket once from Bug Tracking.
    """
    if latest is None:
        return ["NOT RUN", "", "", "", "", ""]
    tracking = {item["bug_id"].upper(): item for item in bugs or []}
    rows = [tracking.get(bug_id.upper()) for bug_id in split_bug_ids(latest["bug_id"])]
    priority = _joined([row["bug_priority"] if row else "" for row in rows])
    status = _joined([row["bug_status"] if row else "" for row in rows])
    return [latest["status"], latest["execution_date"], latest["bug_id"], priority, status, latest["note"]]


def _joined(values: list[str]) -> str:
    if not any(values):
        return ""
    return "; ".join(value or "-" for value in values)


def bug_rows(model: dict[str, object]) -> list[dict[str, str]]:
    """Rows of the workbook's Bug Tracking sheet: the Bug Tracking table, then any BUG ID of the history without a row."""
    rows = [dict(item) for item in model["bugs"]]
    known = {item["bug_id"].upper() for item in rows}
    for run in model["executions"]:
        for bug_id in split_bug_ids(run["bug_id"]):
            if bug_id.upper() not in known:
                known.add(bug_id.upper())
                rows.append({key: "" for key in BUG_TRACKING_KEYS} | {"bug_id": bug_id})
    return rows


def parse_executions(text: str, known_ids: set[str]) -> list[dict[str, str]]:
    """Parse the optional `## Execution History` table. Returns [] when the section is absent."""
    if not any(line.strip() == EXECUTION_HEADING for line in text.splitlines()):
        return []
    headers, rows = find_table_after_heading(text, EXECUTION_HEADING)
    if headers != EXECUTION_HEADERS:
        raise ValueError(f"noncanonical Execution History headers/order: {headers}")
    records: list[dict[str, str]] = []
    for row in rows:
        record = {key: row[header].strip() for header, key in zip(EXECUTION_HEADERS, EXECUTION_KEYS)}
        parse_execution_date(record["execution_date"])
        if record["test_case_id"] not in known_ids:
            raise ValueError(f"Execution History references unknown Test Case ID: {record['test_case_id']}")
        if record["status"] not in EXECUTION_STATUSES:
            raise ValueError(f"invalid Execution History status for {record['test_case_id']}: {record['status']!r}")
        records.append(record)
    return records


def source_checksum(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _split_row(line: str) -> list[str]:
    text = line.strip()
    if not text.startswith("|") or not text.endswith("|"):
        raise ValueError(f"not a Markdown table row: {line}")
    text = text[1:-1]
    cells: list[str] = []
    current: list[str] = []
    escaped = False
    for char in text:
        if escaped:
            current.append(char)
            escaped = False
        elif char == "\\":
            escaped = True
            current.append(char)
        elif char == "|":
            cells.append("".join(current).strip().replace("\\|", "|"))
            current = []
        else:
            current.append(char)
    cells.append("".join(current).strip().replace("\\|", "|"))
    return cells


def parse_table(lines: list[str], start: int) -> tuple[list[str], list[dict[str, str]], int]:
    headers = _split_row(lines[start])
    if start + 1 >= len(lines):
        raise ValueError("table separator is missing")
    separator = _split_row(lines[start + 1])
    if len(separator) != len(headers) or not all(re.fullmatch(r":?-{3,}:?", cell.replace(" ", "")) for cell in separator):
        raise ValueError("invalid Markdown table separator")
    rows: list[dict[str, str]] = []
    idx = start + 2
    while idx < len(lines) and lines[idx].strip().startswith("|"):
        cells = _split_row(lines[idx])
        if len(cells) != len(headers):
            raise ValueError(f"table row has {len(cells)} cells; expected {len(headers)} at line {idx + 1}")
        rows.append(dict(zip(headers, cells)))
        idx += 1
    return headers, rows, idx


def find_table_after_heading(text: str, heading: str) -> tuple[list[str], list[dict[str, str]]]:
    lines = text.splitlines()
    heading_index = next((i for i, line in enumerate(lines) if line.strip() == heading), None)
    if heading_index is None:
        raise ValueError(f"missing canonical heading: {heading}")
    for idx in range(heading_index + 1, len(lines)):
        if lines[idx].startswith("## ") and idx > heading_index + 1:
            break
        if lines[idx].strip().startswith("|"):
            headers, rows, _ = parse_table(lines, idx)
            return headers, rows
    raise ValueError(f"missing canonical table under {heading}")


def _normalize_steps(value: str) -> list[str]:
    parts = re.split(r"\s*<br\s*/?>\s*|\r?\n", value, flags=re.I)
    return [part.strip() for part in parts if part.strip()]


def parse(path: str | Path, check_bug_links: bool = True) -> dict[str, object]:
    source = Path(path)
    text = source.read_text(encoding="utf-8-sig")
    if re.search(r"^###\s+TC-", text, flags=re.M):
        raise ValueError("section-per-testcase representation is non-canonical")
    headers, raw_rows = find_table_after_heading(text, "## Test Cases")
    if headers != HEADERS:
        raise ValueError(f"noncanonical Test Case headers/order: {headers}")
    records: list[dict[str, object]] = []
    seen: set[str] = set()
    for row in raw_rows:
        tc_id = row["Test Case ID"].strip()
        if not re.fullmatch(r"TC-[A-Za-z0-9-]+", tc_id):
            raise ValueError(f"invalid Test Case ID: {tc_id}")
        if tc_id in seen:
            raise ValueError(f"duplicate Test Case ID: {tc_id}")
        seen.add(tc_id)
        record: dict[str, object] = {}
        for header in HEADERS:
            key = FIELD_MAP[header]
            record[key] = _normalize_steps(row[header]) if header == "Test Steps" else row[header].strip()
        records.append(record)
    executions = parse_executions(text, seen)
    bugs = parse_bug_tracking(text)
    if bugs and check_bug_links:
        tracked = {item["bug_id"].upper() for item in bugs}
        for run in executions:
            for bug_id in split_bug_ids(run["bug_id"]):
                if bug_id.upper() not in tracked:
                    raise ValueError(f"BUG ID {bug_id} of {run['test_case_id']} has no row in Bug Tracking; run sync_bugs.py")
    return {
        "schema_version": "1.0",
        "artifact_type": "test-cases",
        "source_path": source.as_posix(),
        "source_checksum": source_checksum(source),
        "records": records,
        "executions": executions,
        "bugs": bugs,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input")
    parser.add_argument("--output")
    args = parser.parse_args()
    try:
        model = parse(args.input)
    except Exception as exc:
        print(f"ERROR {exc}")
        return 1
    body = json.dumps(model, indent=2, ensure_ascii=False) + "\n"
    if args.output:
        Path(args.output).write_text(body, encoding="utf-8")
        print(f"Parsed {len(model['records'])} testcase(s) -> {args.output}")
    else:
        print(body, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
