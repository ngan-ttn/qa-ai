# Export Conventions

Use this rule whenever an agent exports Test Scenarios, Test Cases, Coverage Review, or Regression Analysis to XLSX/CSV.

`shared/standards/Export.md` and `scripts/export/` stay canonical for full detail. This rule pins the invariants.

## Source of Truth

- The canonical Markdown artifact is the source of truth. An export is a derived copy; an edited export never silently replaces the Markdown.
- Export only from the canonical table: `## Test Scenarios` (9 columns) or `## Test Cases` (10 columns). Do not export section-per-item content. Fail rather than reinterpret a malformed artifact.
- Never manufacture missing values. Unknown or unresolved values stay explicit.
- Preserve unique IDs, record count, field values, ordered steps, expected results, and traceability. Matching row counts alone are not enough.
- A generated test case file is named after the FRS: `<FRS>.md` / `<FRS>.xlsx`. When more than one version is kept, every file of that set carries the version, starting at `v1.0`.

## Workbooks

- Test-scenario XLSX: one `Test Scenarios` sheet, the 9 canonical columns, `#002060` header with white Times New Roman text, no execution columns.
- Test-case XLSX: the 10 canonical columns, then `Status`, `Execution Date`, `BUG ID`, `Bug Priority`, `Bug Status`, `Note`.
- `Status`, `Execution Date`, `BUG ID`, and `Note` come from the latest row of each test case in the optional `## Execution History` table of the Markdown source. `Execution Date` uses `mm/dd/yyyy`.
- `Bug Priority` and `Bug Status` come from the optional `## Bug Tracking` table for every `BUG ID` of that latest row.
- The workbook also has a `Bug Tracking` sheet with one row per ticket: `Bug ID`, `Type`, `Bug Priority`, `Bug Status`, `Jira Status`, `Updated`, `Note`.
- The first sheet is `Report Test Case`. Test-case counts use the `Test Cases` sheet. Bug counts use distinct tickets on the `Bug Tracking` sheet.
- A test case with no history row gets `Status` `NOT RUN` and empty `Execution Date`, `BUG ID`, `Bug Priority`, `Bug Status`, and `Note`.
- Record results in the Markdown file with `scripts/export/record_execution.py`, then export again. Do not type results into the workbook.
- CSV is the canonical columns only.

## Allowed Values

| Field | Values |
|---|---|
| Test-case `Status` | `PASS`, `FAIL`, `NOT RUN`, `PENDING` |
| `Bug Priority` | `Critical`, `High`, `Medium`, `Low` (same scale as `workflows/bug-logging`) |
| `Bug Status` | `Open`, `In Progress`, `Ready to Test`, `Done` |

Test-case `Priority` (the canonical column) is a separate scale: `High` / `Medium` / `Low`.

## Boundaries

- Export does not create defects, store execution history, or approve anything.
- Do not invent a vendor import schema. Only the verified generic profile is supported.
- Write a sidecar `<artifact>.export.json` (source checksum, record count, timestamp); a changed source checksum makes the export `Stale`.
- Run `scripts/export/validate_export.py` against the source and the export before delivering.
