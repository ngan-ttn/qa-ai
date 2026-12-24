# Export Scripts

The export group contains both the existing generic structured-data exporters and the Phase 17 canonical-artifact export layer.

## Canonical Artifact Export

```text
Canonical Markdown
→ strict parser
→ normalized export model
→ generic XLSX/CSV
→ export metadata
→ integrity validation
```

| Script | Responsibility |
|---|---|
| `parse_scenarios.py` | Parse the single canonical Test Scenario table into normalized records. |
| `parse_testcases.py` | Parse the single canonical Test Case table into normalized records. |
| `parse_coverage.py` | Parse the canonical Coverage Review finding inventory and preserve canonical statuses. |
| `parse_regression.py` | Parse regression impact records and the three canonical scope tiers. |
| `export_artifact.py` | Render supported canonical artifacts to generic XLSX/CSV and write provenance sidecars. |
| `validate_export.py` | Compare canonical source semantics with XLSX/CSV round-trip data and sidecar metadata. |
| `record_execution.py` | Append execution results to `## Execution History` of a canonical `Test-Cases.md` and export the sibling `Test-Cases.xlsx` again. Keeps a linked BUG ID. |
| `sync_bugs.py` | Update `## Bug Tracking` (type, priority, status) from Jira for every BUG ID of a canonical `Test-Cases.md` and export the sibling `Test-Cases.xlsx` again. |
| `validate_acceptance_evidence.py` | Validate that an acceptance-evidence pack lists every defined test case and that Complete rows point to existing evidence files. |
| `validate_ui_verification.py` | Validate UI Project Profile, Design Inventory, Design Baseline, and UI Verification Report canonical tables, IDs, classifications, approval status, and Pass/Fail/Blocked status. |

## Execution History

Execution results and their history live in the Markdown test case file, in an append-only `## Execution History` table (`Execution Date` as `mm/dd/yyyy`, `Test Case ID`, `Status`, `Build / Environment`, `BUG ID`, `Note`). The test-case workbook shows the latest row of each case in `Status`, `Execution Date`, `BUG ID`, and `Note`, and the ticket's `Bug Priority` and `Bug Status` from `## Bug Tracking`.

```bash
python scripts/export/record_execution.py workspace/projects/Demo/TestCase/KAN-16/KAN-16.md results.json --environment "Chrome 159, build 1.1.0" --date 12/22/2026
```

`results.json` is an array of `{"id": "TC-001", "status": "PASS", "note": "...", "bug_id": "optional"}`. The date defaults to today. Dates must be real `mm/dd/yyyy` dates; unknown test case IDs and invalid statuses are rejected before the file is changed. If a `Test-Cases.xlsx` exists next to the Markdown file it is exported again (`--no-export` skips this); when the workbook is open in Excel the Markdown file is still updated and the script reports that the workbook was not written.

**A BUG ID is never lost.** When a result does not name a `bug_id`, the BUG ID(s) of the previous latest row of that test case are copied, so a retest that passes after the fix keeps its ticket. A `bug_id` named in the result is added to the ones already linked. A BUG ID that has no row in `## Bug Tracking` yet gets an empty row there.

## Bug Tracking

Priority and status of the linked tickets (Bug, Task, Story, ...) live once per ticket in the `## Bug Tracking` table of the Markdown file (`Bug ID`, `Type`, `Bug Priority`, `Bug Status`, `Jira Status`, `Updated`, `Note`). `sync_bugs.py` reads each ticket from Jira (read only) and updates the table; the workbook columns `Bug Priority` and `Bug Status` then follow it.

```bash
python scripts/export/sync_bugs.py workspace/projects/Demo/TestCase/KAN-9/KAN-9.md
```

Jira status maps to `Bug Status` as `To Do`, `Waiting to Confirm`, `Reopened` -> `Open`; `In Progress`, `In Review` -> `In Progress`; `Ready to Test` -> `Ready to Test`; `Done` -> `Done`. The raw Jira status stays in `Jira Status`. A status outside the table leaves `Bug Status` empty and is reported. The table is `JIRA_STATUS_MAP` in the script; change it for another Jira workflow. Run it again whenever a ticket changes on Jira (it only changes `Updated` for rows that changed).

## Document Export (Word / PDF)

`export_document.py` exports requirement and other prose Markdown documents to Word (`.docx`) or PDF. The user chooses one format per run.

```bash
python scripts/export/export_document.py workspace/projects/Demo/Requirement/REQUIREMENTS.md --format docx
python scripts/export/export_document.py workspace/projects/Demo/Requirement/REQUIREMENTS.md --format pdf --output exports/REQUIREMENTS.pdf
python scripts/export/export_document.py workspace/projects/Demo/Requirement/REQUIREMENTS.md   # asks: 1 = Word, 2 = PDF
```

- Without `--format`, an interactive terminal prompts for the format; a non-interactive run fails.
- Default output is `exports/` next to the source, named after the source file.
- Dependencies: `python-docx` (Word) and `PyMuPDF` (PDF). PDF needs a Unicode TrueType font (Segoe UI/Arial/etc. are found automatically; override with `--font`).
- The output is text-checked against the source and a `<output>.export.json` sidecar is written. `--no-verify` skips the check.

## Existing Generic Exporters

`export_excel.py`, `export_markdown.py`, and `package_output.py` remain backward-compatible generic utilities. They are not the canonical Markdown artifact parser layer.

## Supported Baseline

Phase 17 supports the `generic` profile only unless a vendor import contract is independently verified.

```bash
python scripts/export/export_artifact.py artifacts/Test-Scenarios.md --type test-scenarios --format xlsx --output exports/generic/Test-Scenarios.xlsx
python scripts/export/validate_export.py artifacts/Test-Scenarios.md exports/generic/Test-Scenarios.xlsx --type test-scenarios
python scripts/export/export_artifact.py artifacts/Test-Cases.md --type test-cases --format xlsx --output exports/generic/Test-Cases.xlsx
python scripts/export/validate_export.py artifacts/Test-Cases.md exports/generic/Test-Cases.xlsx --type test-cases
```

Canonical rules are defined in `shared/standards/Export.md`.
