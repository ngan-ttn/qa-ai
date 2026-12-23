# Export Standard

> Version: 1.0.0  
> Status: Draft  
> Last Updated: 2026-12-22

## Purpose

This standard defines how canonical QA-AI Markdown artifacts are converted into operational spreadsheet, CSV, and test-management import representations without changing the canonical artifact semantics.

The canonical Markdown artifact remains the source of truth. Every export is a derived representation.

---

## Core Contract

```text
Canonical Markdown Artifact
        ↓ strict parser
Normalized Export Model
        ↓ renderer/profile
Derived Export
```

An edited export MUST NOT silently replace or redefine the canonical Markdown source.

Phase 17 baseline supports:

- `Test-Scenarios.md`;
- `Test-Cases.md`;
- `Coverage-Review.md`;
- `Regression-Analysis.md`;
- generic XLSX/CSV export.

Vendor-specific profiles may be added only when the external import contract is verified. QA-AI MUST NOT invent a vendor schema.

---

## Normalized Models

Normalized models remove presentation-only Markdown syntax while preserving semantic fields, IDs, ordering, traceability, and status/tier semantics.

For Test Cases, numbered steps represented with `<br>` in Markdown are normalized into an ordered list. Renderers may convert that list into real line breaks for XLSX/CSV.

Unknown or unresolved values remain explicit. Export tooling MUST NOT manufacture missing values.

---

## Strict Parsing

Parsers MUST consume the canonical artifact representation. They MUST fail rather than silently reinterpret noncanonical structures when required headers or inventory representations are missing.

For Test Scenarios:

- the source inventory is the single table under `## Test Scenarios`;
- each `SC-*` appears exactly once;
- the 9 canonical column names and order from `shared/templates/Scenario.md` are preserved.

For Test Cases:

- the source inventory is the single table under `## Test Cases`;
- each `TC-*` appears exactly once;
- section-per-testcase content is not a supported canonical input;
- the canonical column names and order are preserved.

---

## Export Integrity

Every export MUST preserve, where applicable:

- unique record IDs;
- record count;
- field values;
- ordered steps;
- expected results;
- priority/status/tier semantics;
- traceability references.

Equal row counts alone are insufficient. A duplicate ID plus a missing ID is a validation failure even when total counts match.

Presentation-equivalent transformations such as Markdown `<br>` to an XLSX line break are allowed when normalized semantics remain equal.

---

## Export Metadata

Each generated export SHOULD have a sidecar `<artifact>.export.json` recording at least:

- schema version;
- artifact type;
- canonical source path;
- source SHA-256;
- export path and format;
- export profile;
- normalized record count;
- export timestamp;
- framework Git revision when available.

The source checksum is the deterministic freshness baseline for the export.

---

## Export Freshness

Export freshness is separate from artifact lifecycle.

```text
Current — source checksum matches export metadata
Stale   — source checksum differs from export metadata
```

Exports do not use the canonical artifact Draft/Review/Approved lifecycle.

---

## XLSX Rules

Generic spreadsheets SHOULD:

- preserve canonical column order;
- use one primary record per row;
- freeze the header row;
- enable filters;
- wrap multiline content;
- render ordered test steps with real line breaks;
- avoid merged cells that impair filtering/import;
- preserve UTF-8 text and identifiers.

Styling is operational only and MUST NOT encode new QA semantics.

A test-scenario XLSX is a single `Test Scenarios` sheet with the 9 canonical columns and the same `#002060` header styling. It adds no execution columns, report sheet, or charts. CSV is the same 9 columns.

A test-case XLSX keeps the 10 canonical columns first, then adds execution columns:

```text
Status | Execution Date | BUG ID | Bug Priority | Bug Status | Note
```

`Status`, `Execution Date`, `BUG ID`, and `Note` are taken from the latest row of each test case in the optional `## Execution History` table of the Markdown source (`shared/templates/TestCase.md`). `Execution Date` is written as a real date cell formatted `mm/dd/yyyy` (the cell can be edited as a date). Excel for the web shows a calendar when such a cell is double-clicked. Excel for Windows desktop has no built-in calendar on a date cell; the date is typed or the cell is edited. The export file is named after the Markdown source stem (`shared/templates/TestCase.md`, File Name). A test case with no history row gets `NOT RUN` and empty date, `BUG ID`, and `Note`. `Bug Priority` and `Bug Status` are read from the optional `## Bug Tracking` table of the Markdown source for every `BUG ID` of the latest row of the case and are joined with `; ` in the same order as `BUG ID` (`-` when a ticket has no value); they are informational for the reader. The workbook also has a `Bug Tracking` sheet with one row per ticket (`Bug ID`, `Type`, `Bug Priority`, `Bug Status`, `Jira Status`, `Updated` as a date cell, `Note`). The workbook is a derived, read-only view: record results in the Markdown file (`scripts/export/record_execution.py`) and export again; a result typed only into the workbook is replaced by the next export and fails export validation.

Title rows use a dark blue fill (`#002060`) with white Times New Roman text. On the test-case workbook that is the `Test Cases` header row and the report table titles. A test case that has no execution history gets `Status` `NOT RUN` and empty `Execution Date`, `BUG ID`, `Bug Priority`, `Bug Status`, and `Note`. Test-case status values are `PASS`, `FAIL`, `NOT RUN`, and `PENDING`. Bug priority values are `Critical`, `High`, `Medium`, and `Low`, the same scale used when logging a bug (`workflows/bug-logging`). The report counts and pie chart include all four. Bug status values are `Open`, `In Progress`, `Ready to Test`, and `Done`. The first sheet is `Report Test Case`. It shows total test cases, colored status counts, total bugs, bug priority, and bug status, each with a pie chart driven by formulas: test cases are counted over the `Test Cases` sheet and bugs are counted once per ticket over the `Bug Tracking` sheet, so a test case with several bugs adds each bug to its own priority and status. The export does not create defects, keep its own execution history, or replace the canonical Markdown artifact; the history lives in the Markdown file. CSV export remains the 10 canonical columns only.

---

## CSV Rules

Generic CSV output MUST:

- use one primary record per row;
- quote multiline content correctly;
- preserve unique IDs and canonical field order;
- encode multiline steps as embedded line breaks;
- remain importable by common spreadsheet tools.

UTF-8 with BOM is recommended for Windows/Excel interoperability.

---

## Coverage Semantics

Coverage exports MUST preserve the canonical sufficiency statuses exactly:

```text
Covered
Weakly Covered
Gap
Blocked
```

Legacy or vendor-specific labels MUST NOT replace canonical semantics inside the normalized model.

---

## Regression Semantics

Regression exports MUST preserve both the impact inventory and the three canonical execution-scope tiers:

```text
Minimum / Release-Gate Regression
Recommended Regression
Full Changed-Feature Verification
```

Tier membership and reported counts MUST reconcile with the unique selected test case IDs.

---

## Profiles

An export profile maps normalized QA-AI fields to a target file/import representation.

`generic` is the Phase 17 baseline profile.

A vendor profile MUST NOT be marked supported until its required columns, value constraints, and import behavior are verified from an authoritative specification or validated sample.

Profiles define mapping only. They do not authorize REST/API synchronization or bidirectional updates.

---

## Round-Trip Validation

Phase 17 round-trip validation means:

```text
Markdown
→ Normalized Model A
→ XLSX/CSV
→ Normalized Model B
→ semantic comparison
```

It does not mean writing exported data back into the canonical Markdown source.

---

## Document Export (Word / PDF)

Requirement and other prose documents (for example `REQUIREMENTS.md`) are exported as documents, not as spreadsheets. Supported formats are `docx` (Word) and `pdf`; Excel/CSV are not offered for these documents.

- The user selects exactly one format per export run (`--format docx|pdf`, or an interactive prompt when the flag is omitted in a terminal). A non-interactive run without `--format` MUST fail instead of choosing a format.
- The Markdown source remains the source of truth; the Word/PDF file is derived and MUST NOT be edited back into the source.
- Supported Markdown subset: headings, paragraphs, bold/italic/inline code, links, bullet/numbered lists, block quotes, fenced code, horizontal rules, and tables. Unsupported constructs MUST NOT be silently dropped.
- After writing the file, the exporter extracts text from the output and checks that every source paragraph, list item, and table cell is present; a missing item is a validation failure and the run exits non-zero.
- A sidecar `<output>.export.json` records artifact type `document`, source path, source SHA-256, format, profile `generic`, block count, timestamp, and framework Git revision.
- PDF rendering requires a Unicode TrueType font that covers the source text (Vietnamese included); the exporter searches common system fonts and accepts `--font`.

---

## Workspace Location

Operational exports belong under:

```text
workspace/projects/<project>/features/<feature>/exports/
```

`exports/` is derived content and is not part of the canonical artifact baseline.

---

## Out of Scope

This standard does not define:

- test execution results, except that the current status, date, bug, and note are read from `## Execution History` of the Markdown source (see above);
- bug/defect synchronization;
- Jira/AIO/TestRail/Xray API writes;
- bidirectional synchronization;
- requirement/change interpretation;
- regression-scope generation;
- Excel/CSV overwrite of canonical Markdown.

---

## Validation Requirements

Before an export is accepted, verify that:

- canonical source parsing succeeds;
- unique IDs reconcile;
- record counts reconcile;
- mandatory semantic fields survive export/import normalization;
- multiline steps/outcomes are preserved;
- source checksum/provenance is recorded;
- stale exports are detectable;
- unsupported vendor mappings are not invented.

A semantic-loss, duplicate-ID, missing-ID, or source-count mismatch is a validation failure.
