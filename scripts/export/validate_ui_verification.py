"""Validate UI-Project-Profile.md, Design-Inventory.md, Design-Baseline.md, and UI-Verification-Report.md.

Usage:
    python scripts/export/validate_ui_verification.py --profile UI-Project-Profile.md
    python scripts/export/validate_ui_verification.py --inventory Design-Inventory.md
    python scripts/export/validate_ui_verification.py --baseline Design-Baseline.md
    python scripts/export/validate_ui_verification.py --report UI-Verification-Report.md
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

EXPORT_DIR = Path(__file__).resolve().parent
if str(EXPORT_DIR) not in sys.path:
    sys.path.insert(0, str(EXPORT_DIR))
from parse_testcases import find_table_after_heading  # noqa: E402

PROFILE_HEADING = "## Required Inputs"
PROFILE_HEADERS = ["Field", "Value", "Classification", "Traceability"]
PROFILE_REQUIRED_FIELDS = [
    "Project ID",
    "Figma URL",
    "Inspect Access",
    "Website URL",
    "Viewport",
    "Frame Scope",
    "Screen ID",
    "Environment",
]
PROFILE_INSPECT_ACCESS = {"Readable", "Blocked"}
SECRET_RE = re.compile(r"(password|passwd|token|secret|api[_-]?key)\s*[:=]", re.I)

BASELINE_HEADING = "## Baseline Inputs"
BASELINE_HEADERS = ["Field", "Value", "Classification", "Traceability"]
BASELINE_REQUIRED_FIELDS = [
    "Baseline ID",
    "Approval Status",
    "Design Inventory Path",
    "Design Inventory Checksum",
    "UI Suite Path",
    "Frame Scope",
    "Screen ID",
    "Viewport",
    "Baseline Screenshot",
]
BASELINE_STATUSES = {"Draft", "Review", "Approved", "Superseded"}

INVENTORY_HEADING = "## Design Facts"
INVENTORY_HEADERS = [
    "Fact ID",
    "Frame",
    "Element / Component",
    "Property",
    "Value",
    "Classification",
    "Traceability",
]
INVENTORY_CLASSIFICATIONS = {"Confirmed", "Unknown"}
FACT_ID_RE = re.compile(r"^DF-\d+$")

REPORT_HEADING = "## Verification Results"
REPORT_HEADERS = [
    "Check ID",
    "Screen / Frame",
    "Element / Component",
    "Check Type",
    "Viewport / State",
    "Oracle",
    "Observed",
    "Status",
    "Evidence",
    "Traceability",
]
REPORT_STATUSES = {"Pass", "Fail", "Blocked"}
CHECK_ID_RE = re.compile(r"^(UI|UV)-\d+$")
SECTION_FACT_RE = re.compile(r"^###\s+DF-", re.M)
SECTION_CHECK_RE = re.compile(r"^###\s+(UI|UV)-", re.M)


def validate_profile(path: Path) -> list[str]:
    errors: list[str] = []
    text = path.read_text(encoding="utf-8-sig")
    if SECRET_RE.search(text):
        errors.append("profile must not store secrets")
    try:
        headers, rows = find_table_after_heading(text, PROFILE_HEADING)
    except ValueError as exc:
        return [str(exc)]
    if headers != PROFILE_HEADERS:
        errors.append(f"noncanonical Required Inputs headers/order: {headers}")
        return errors
    if not rows:
        errors.append("Required Inputs table has no rows")
        return errors

    seen: dict[str, str] = {}
    for row in rows:
        field = row["Field"].strip()
        value = row["Value"].strip()
        classification = row["Classification"].strip()
        if not field:
            errors.append("Required Inputs row is missing Field")
            continue
        if field in seen:
            errors.append(f"duplicate Required Inputs field: {field}")
        seen[field] = value
        if field in PROFILE_REQUIRED_FIELDS and not value:
            errors.append(f"{field}: Value is required")
        if classification not in {"Confirmed", "Unknown"} and "/" not in classification:
            errors.append(f"{field}: Classification must be Confirmed, Unknown, or Confirmed / Unknown")
        if SECRET_RE.search(value):
            errors.append(f"{field}: Value must not store secrets")
    for field in PROFILE_REQUIRED_FIELDS:
        if field not in seen:
            errors.append(f"missing required field: {field}")
    inspect_access = seen.get("Inspect Access", "")
    if inspect_access and inspect_access not in PROFILE_INSPECT_ACCESS:
        errors.append("Inspect Access must be Readable or Blocked")
    return errors


def validate_baseline(path: Path, require_approved: bool = False) -> list[str]:
    errors: list[str] = []
    text = path.read_text(encoding="utf-8-sig")
    if SECRET_RE.search(text):
        errors.append("baseline must not store secrets")
    try:
        headers, rows = find_table_after_heading(text, BASELINE_HEADING)
    except ValueError as exc:
        return [str(exc)]
    if headers != BASELINE_HEADERS:
        errors.append(f"noncanonical Baseline Inputs headers/order: {headers}")
        return errors
    if not rows:
        errors.append("Baseline Inputs table has no rows")
        return errors

    seen: dict[str, str] = {}
    for row in rows:
        field = row["Field"].strip()
        value = row["Value"].strip()
        if not field:
            errors.append("Baseline Inputs row is missing Field")
            continue
        if field in seen:
            errors.append(f"duplicate Baseline Inputs field: {field}")
        seen[field] = value
        if field in BASELINE_REQUIRED_FIELDS and not value:
            errors.append(f"{field}: Value is required")
        if SECRET_RE.search(value):
            errors.append(f"{field}: Value must not store secrets")
    for field in BASELINE_REQUIRED_FIELDS:
        if field not in seen:
            errors.append(f"missing required field: {field}")
    status = seen.get("Approval Status", "")
    if status and status not in BASELINE_STATUSES:
        errors.append("Approval Status must be Draft, Review, Approved, or Superseded")
    if require_approved and status != "Approved":
        errors.append("regression execution requires Approval Status Approved")
    baseline_id = seen.get("Baseline ID", "")
    if baseline_id and not re.fullmatch(r"BL-\d+", baseline_id):
        errors.append(f"invalid Baseline ID: {baseline_id}")
    return errors


def validate_inventory(path: Path) -> list[str]:
    errors: list[str] = []
    text = path.read_text(encoding="utf-8-sig")
    if SECTION_FACT_RE.search(text):
        errors.append("section-per-fact representation is non-canonical")
    try:
        headers, rows = find_table_after_heading(text, INVENTORY_HEADING)
    except ValueError as exc:
        return [str(exc)]
    if headers != INVENTORY_HEADERS:
        errors.append(f"noncanonical Design Facts headers/order: {headers}")
        return errors
    if not rows:
        errors.append("Design Facts table has no rows")
        return errors

    seen: set[str] = set()
    for row in rows:
        fact_id = row["Fact ID"].strip()
        classification = row["Classification"].strip()
        value = row["Value"].strip()
        if not FACT_ID_RE.fullmatch(fact_id):
            errors.append(f"invalid Fact ID: {fact_id or '<empty>'}")
        elif fact_id in seen:
            errors.append(f"duplicate Fact ID: {fact_id}")
        seen.add(fact_id)
        if classification not in INVENTORY_CLASSIFICATIONS:
            errors.append(f"{fact_id}: Classification must be Confirmed or Unknown")
        if classification == "Unknown" and value and value != "Unknown":
            errors.append(f"{fact_id}: Unknown classification must keep Value as Unknown")
        if classification == "Confirmed" and (not value or value == "Unknown"):
            errors.append(f"{fact_id}: Confirmed fact is missing a design value")
        for column in ("Frame", "Element / Component", "Property", "Traceability"):
            if not row[column].strip():
                errors.append(f"{fact_id}: empty {column}")
    return errors


def validate_report(path: Path, require_evidence_files: bool = False) -> list[str]:
    errors: list[str] = []
    text = path.read_text(encoding="utf-8-sig")
    if SECTION_CHECK_RE.search(text):
        errors.append("section-per-check representation is non-canonical")
    try:
        headers, rows = find_table_after_heading(text, REPORT_HEADING)
    except ValueError as exc:
        return [str(exc)]
    if headers != REPORT_HEADERS:
        errors.append(f"noncanonical Verification Results headers/order: {headers}")
        return errors
    if not rows:
        errors.append("Verification Results table has no rows")
        return errors

    seen: set[str] = set()
    prefixes: set[str] = set()
    counts = {name: 0 for name in REPORT_STATUSES}
    base = path.parent

    for row in rows:
        check_id = row["Check ID"].strip()
        status = row["Status"].strip()
        oracle = row["Oracle"].strip()
        observed = row["Observed"].strip()
        evidence = row["Evidence"].strip()
        match = CHECK_ID_RE.fullmatch(check_id)
        if not match:
            errors.append(f"invalid Check ID: {check_id or '<empty>'}")
        elif check_id in seen:
            errors.append(f"duplicate Check ID: {check_id}")
        else:
            prefixes.add(match.group(1))
        seen.add(check_id)
        if status not in REPORT_STATUSES:
            errors.append(f"{check_id}: Status must be Pass, Fail, or Blocked")
        else:
            counts[status] += 1
        if not oracle or oracle == "Unknown":
            errors.append(f"{check_id}: Oracle must be a source-grounded expected value")
        if status in {"Pass", "Fail"}:
            if not observed:
                errors.append(f"{check_id}: {status} row is missing Observed")
            if not evidence:
                errors.append(f"{check_id}: {status} row is missing Evidence")
            elif require_evidence_files:
                evidence_path = (base / evidence).resolve()
                if not evidence_path.is_file():
                    errors.append(f"{check_id}: evidence file not found: {evidence}")
        if status == "Blocked" and not observed and not evidence:
            errors.append(f"{check_id}: Blocked row must record the blocker")
        for column in ("Screen / Frame", "Element / Component", "Check Type", "Viewport / State", "Traceability"):
            if not row[column].strip():
                errors.append(f"{check_id}: empty {column}")

    if prefixes == {"UI", "UV"}:
        errors.append("Verification Results must not mix UI-* and UV-* IDs")
    if sum(counts.values()) != len(rows):
        errors.append("status counts do not reconcile with Verification Results rows")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--profile", type=Path)
    parser.add_argument("--inventory", type=Path)
    parser.add_argument("--baseline", type=Path)
    parser.add_argument("--report", type=Path)
    parser.add_argument("--require-evidence-files", action="store_true")
    parser.add_argument("--require-approved-baseline", action="store_true")
    args = parser.parse_args()
    if not args.profile and not args.inventory and not args.baseline and not args.report:
        parser.error("provide --profile, --inventory, --baseline, and/or --report")

    errors: list[str] = []
    if args.profile:
        errors.extend(f"{args.profile}: {item}" for item in validate_profile(args.profile))
    if args.inventory:
        errors.extend(f"{args.inventory}: {item}" for item in validate_inventory(args.inventory))
    if args.baseline:
        errors.extend(
            f"{args.baseline}: {item}"
            for item in validate_baseline(args.baseline, require_approved=args.require_approved_baseline)
        )
    if args.report:
        errors.extend(
            f"{args.report}: {item}"
            for item in validate_report(args.report, require_evidence_files=args.require_evidence_files)
        )
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        print(f"FAIL: {len(errors)} UI verification issue(s)")
        return 1
    print("PASS: UI design verification artifacts are canonical")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
