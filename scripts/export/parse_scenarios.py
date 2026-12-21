"""Parse canonical QA-AI Test-Scenarios.md into a normalized export model."""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

EXPORT_DIR = Path(__file__).resolve().parent
if str(EXPORT_DIR) not in sys.path:
    sys.path.insert(0, str(EXPORT_DIR))
from parse_testcases import find_table_after_heading, source_checksum

HEADERS = [
    "Scenario ID", "Module / Feature", "Scenario", "Type", "Preconditions / Conditions",
    "Expected Behavior", "Requirement / Rule Traceability", "Risk Traceability", "Priority",
]
FIELD_MAP = {
    "Scenario ID": "scenario_id",
    "Module / Feature": "module_feature",
    "Scenario": "scenario",
    "Type": "type",
    "Preconditions / Conditions": "preconditions_conditions",
    "Expected Behavior": "expected_behavior",
    "Requirement / Rule Traceability": "requirement_rule_traceability",
    "Risk Traceability": "risk_traceability",
    "Priority": "priority",
}


def parse(path: str | Path) -> dict[str, object]:
    source = Path(path)
    text = source.read_text(encoding="utf-8-sig")
    headers, raw_rows = find_table_after_heading(text, "## Test Scenarios")
    if headers != HEADERS:
        raise ValueError(f"noncanonical Test Scenario headers/order: {headers}")
    records: list[dict[str, str]] = []
    seen: set[str] = set()
    for row in raw_rows:
        scenario_id = row["Scenario ID"].strip(" `")
        if not re.fullmatch(r"SC-[A-Za-z0-9-]+", scenario_id):
            raise ValueError(f"invalid Scenario ID: {scenario_id}")
        if scenario_id in seen:
            raise ValueError(f"duplicate Scenario ID: {scenario_id}")
        seen.add(scenario_id)
        record = {FIELD_MAP[h]: row[h].strip() for h in HEADERS}
        record["scenario_id"] = scenario_id
        records.append(record)
    if not records:
        raise ValueError("canonical Test Scenarios table has no records")
    return {
        "schema_version": "1.0",
        "artifact_type": "test-scenarios",
        "source_path": source.as_posix(),
        "source_checksum": source_checksum(source),
        "records": records,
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
        print(f"Parsed {len(model['records'])} scenario(s) -> {args.output}")
    else:
        print(body, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
