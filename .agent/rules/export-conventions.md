# Export Conventions

Use this rule whenever an agent exports Test Scenarios, Test Cases, Coverage Review, or Regression Analysis to XLSX/CSV.

`shared/standards/Export.md` and `scripts/export/` stay canonical for full detail. This rule pins the invariants.

## Source of Truth

- The canonical Markdown artifact is the source of truth. An export is a derived copy; an edited export never silently replaces the Markdown.
- Export only from the canonical table: `## Test Scenarios` (9 columns) or `## Test Cases` (10 columns). Do not export section-per-item content. Fail rather than reinterpret a malformed artifact.
- Never manufacture missing values. Unknown or unresolved values stay explicit.
- Preserve unique IDs, record count, field values, ordered steps, expected results, and traceability. Matching row counts alone are not enough.

## Workbooks

- Test-scenario XLSX: one `Test Scenarios` sheet, the 9 canonical columns, `#002060` header with white Times New Roman text, no execution columns.
- Test-case XLSX: the 10 canonical columns, then `Status`, `BUG ID`, `Bug Priority`, `Bug Status`, `Note`. The first sheet `Report Test Case` has formula-driven counts and pie charts over the `Test Cases` sheet.
- A fresh test-case export sets `Status` to `NOT RUN` and leaves `BUG ID`, `Bug Priority`, `Bug Status`, `Note` empty.
- CSV is the canonical columns only.

## Allowed Values

| Field | Values |
|---|---|
| Test-case `Status` | `PASS`, `FAIL`, `NOT RUN`, `PENDING` |
| `Bug Priority` | `Critical`, `High`, `Medium`, `Low` (same scale as `workflows/bug-logging`) |
| `Bug Status` | `Open`, `In Progress`, `Resolved`, `Closed` |

Test-case `Priority` (the canonical column) is a separate scale: `High` / `Medium` / `Low`.

## Boundaries

- Export does not create defects, store execution history, or approve anything.
- Do not invent a vendor import schema. Only the verified generic profile is supported.
- Write a sidecar `<artifact>.export.json` (source checksum, record count, timestamp); a changed source checksum makes the export `Stale`.
- Run `scripts/export/validate_export.py` against the source and the export before delivering.
