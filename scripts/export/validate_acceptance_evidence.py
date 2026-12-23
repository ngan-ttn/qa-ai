"""Validate an Acceptance-Evidence.md pack against the defined testcase inventory.

The pack must list every defined Test Case ID exactly once. Completeness is counted
at test-case ID level even when execution was grouped by scenario. A Complete row
must point to an existing evidence file.

Usage:
    python scripts/export/validate_acceptance_evidence.py <Acceptance-Evidence.md> --testcases <Test-Cases.md>
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

EXPORT_DIR = Path(__file__).resolve().parent
if str(EXPORT_DIR) not in sys.path:
    sys.path.insert(0, str(EXPORT_DIR))
from parse_testcases import find_table_after_heading, latest_executions, parse  # noqa: E402

HEADING = "## Evidence Inventory"
HEADERS = [
    "Evidence ID",
    "Test Case ID",
    "Scenario ID",
    "Execution Date",
    "Status",
    "Evidence Type",
    "Evidence Path",
    "Capture Scope",
    "Completeness",
]
COMPLETENESS = ["Complete", "Missing Execution", "Missing Evidence", "Blocked"]
CAPTURE_SCOPE = ["Test Case", "Scenario"]
EVIDENCE_TYPES = ["screenshot", "video", "both"]
EXECUTED_STATUSES = ["PASS", "FAIL", "PENDING", "Pass", "Fail", "Blocked"]
IMAGE_SUFFIXES = {".png", ".jpg", ".jpeg", ".webp", ".gif"}
VIDEO_SUFFIXES = {".webm", ".mp4", ".mov", ".mkv"}


def validate(evidence_path: Path, testcase_path: Path) -> list[str]:
    errors: list[str] = []
    model = parse(testcase_path)
    defined = {record["test_case_id"]: record for record in model["records"]}
    latest = latest_executions(model["executions"]) if model["executions"] else {}
    text = evidence_path.read_text(encoding="utf-8-sig")
    try:
        headers, rows = find_table_after_heading(text, HEADING)
    except ValueError as exc:
        return [str(exc)]
    if headers != HEADERS:
        errors.append(f"noncanonical Evidence Inventory headers/order: {headers}")
        return errors

    seen_ids: set[str] = set()
    seen_cases: set[str] = set()
    counts = {name: 0 for name in COMPLETENESS}
    base = evidence_path.parent

    for row in rows:
        evidence_id = row["Evidence ID"].strip()
        tc_id = row["Test Case ID"].strip()
        completeness = row["Completeness"].strip()
        capture_scope = row["Capture Scope"].strip()
        evidence_type = row["Evidence Type"].strip()
        evidence_file = row["Evidence Path"].strip()
        status = row["Status"].strip()

        if not evidence_id:
            errors.append("empty Evidence ID")
        elif evidence_id in seen_ids:
            errors.append(f"duplicate Evidence ID: {evidence_id}")
        seen_ids.add(evidence_id)

        if tc_id in seen_cases:
            errors.append(f"duplicate Test Case ID: {tc_id}")
        seen_cases.add(tc_id)
        if tc_id not in defined:
            errors.append(f"fabricated or unknown Test Case ID: {tc_id}")
            continue

        expected_scenario = str(defined[tc_id].get("scenario_id") or "").strip()
        scenario_id = row["Scenario ID"].strip()
        if expected_scenario and scenario_id and scenario_id != expected_scenario:
            errors.append(f"{tc_id} Scenario ID {scenario_id!r} does not match defined {expected_scenario!r}")

        if completeness not in COMPLETENESS:
            errors.append(f"{tc_id} has invalid Completeness: {completeness!r}")
        else:
            counts[completeness] += 1

        if capture_scope and capture_scope not in CAPTURE_SCOPE:
            errors.append(f"{tc_id} has invalid Capture Scope: {capture_scope!r}")
        if evidence_type and evidence_type not in EVIDENCE_TYPES:
            errors.append(f"{tc_id} has invalid Evidence Type: {evidence_type!r}")

        current = latest.get(tc_id)
        if completeness == "Missing Execution":
            if current:
                errors.append(f"{tc_id} is marked Missing Execution but Execution History has a result")
            if evidence_file:
                errors.append(f"{tc_id} Missing Execution must not claim an evidence path")
        elif completeness == "Complete":
            if not current and status in ("", "NOT RUN"):
                errors.append(f"{tc_id} is Complete without an execution result")
            if status and status not in EXECUTED_STATUSES and status != "NOT RUN":
                errors.append(f"{tc_id} Complete row has unexpected Status: {status!r}")
            if not evidence_file:
                errors.append(f"{tc_id} is Complete without an Evidence Path")
            else:
                candidate = (base / evidence_file).resolve()
                if not candidate.is_file():
                    errors.append(f"{tc_id} evidence file does not exist: {evidence_file}")
                elif evidence_type == "screenshot" and candidate.suffix.lower() not in IMAGE_SUFFIXES:
                    errors.append(f"{tc_id} Evidence Type screenshot requires an image path: {evidence_file}")
                elif evidence_type == "video" and candidate.suffix.lower() not in VIDEO_SUFFIXES:
                    errors.append(f"{tc_id} Evidence Type video requires a video path: {evidence_file}")
            if not evidence_type:
                errors.append(f"{tc_id} is Complete without an Evidence Type")
            if capture_scope not in CAPTURE_SCOPE:
                errors.append(f"{tc_id} is Complete without a valid Capture Scope")
        elif completeness == "Missing Evidence":
            if not current and status in ("", "NOT RUN"):
                errors.append(f"{tc_id} is Missing Evidence but has no execution result")
            if evidence_file:
                candidate = (base / evidence_file).resolve()
                if candidate.is_file():
                    errors.append(f"{tc_id} is Missing Evidence but the evidence file exists: {evidence_file}")

        if current and row["Execution Date"].strip() and row["Execution Date"].strip() != current["execution_date"]:
            errors.append(
                f"{tc_id} Execution Date {row['Execution Date'].strip()!r} does not match latest history {current['execution_date']!r}"
            )
        if current and status and status != current["status"]:
            errors.append(f"{tc_id} Status {status!r} does not match latest history {current['status']!r}")

    missing = sorted(set(defined) - seen_cases)
    extra = sorted(seen_cases - set(defined))
    if missing:
        errors.append(f"defined test cases missing from evidence inventory: {missing}")
    if extra:
        errors.append(f"evidence inventory contains IDs outside the defined suite: {extra}")
    if len(seen_cases) != len(defined):
        errors.append(
            f"defined-case count {len(defined)} does not equal unique evidence Test Case IDs {len(seen_cases)}"
        )
    if sum(counts.values()) != len(rows):
        errors.append("completeness totals do not reconcile with evidence rows")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("evidence")
    parser.add_argument("--testcases", required=True)
    args = parser.parse_args()
    evidence_path = Path(args.evidence).resolve()
    testcase_path = Path(args.testcases).resolve()
    if not evidence_path.is_file():
        print(f"ERROR evidence artifact not found: {evidence_path}")
        return 1
    if not testcase_path.is_file():
        print(f"ERROR testcase artifact not found: {testcase_path}")
        return 1
    try:
        errors = validate(evidence_path, testcase_path)
    except Exception as exc:
        print(f"ERROR {exc}")
        return 1
    if errors:
        for error in errors:
            print(f"ERROR {error}")
        print(f"FAIL: {len(errors)} acceptance-evidence issue(s)")
        return 1
    print(f"PASS acceptance evidence: {evidence_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
