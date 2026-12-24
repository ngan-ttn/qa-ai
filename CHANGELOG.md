# Changelog

All notable changes to the QA-AI framework are documented in this file.

The project is currently under active development. The current repository version remains `1.0.0`; roadmap phase completion does not by itself create a new release version.

---

## [Unreleased] - 2026-08-14

### Added

- Added `workflows/ui-design-setup` and `workflows/ui-regression-execution`, with `/setup-ui-design` and `/run-ui-regression`. The Design Inventory remains the design specification. Regression requires a QC-approved `Design-Baseline.md`. Playwright Test executes the approved `UI-*` suite; Playwright MCP stays optional. AI must not approve baselines or defects, and must not change expected values to make checks pass.
- Added `shared/templates/Design-Baseline.md` and Playwright Test runtime files under `tools/playwright-ui` for DOM/CSS/geometry/screenshot/console/network capture and comparison.
- Documented runtime limitations: Figma MCP or Playwright MCP may be unavailable. Missing Inspect remains `Blocked`. Playwright Test stays the repeatable engine. Screenshot pixel comparison stays evidence unless the project supplies a visual tolerance.
- Playwright Test now reads `UI-*` Test Steps and executes overlay actions (`click`, `fill`, `press`, `hover`, `waitFor`). Missing action locators stay `Blocked`; selectors are not invented from step text.
- Locked UI architecture principles: Markdown is the official QA source; JSON is runtime only; Figma Inspect is the design oracle; approved `UI-Tests.md` is the UI assertion oracle; a QC-approved baseline screenshot is the visual comparison image; DevTools confirms locators; Playwright Test executes; Pixelmatch stores visual evidence; the Agent proposes defects and QC decides; baselines are not auto-updated; regression runs only when suite and baseline are both `Approved`. Website CSS/text and prior DevTools measurements must not become expected values. Tolerance, mask, and severity stay undefined unless the project supplied them.
- QC-approved UI defects from the same screen in one run are logged in one ticket. The ticket uses the `UI Defects` table `STT | Screen | Steps/Actual | Expected`, with the supplied screen name, full steps, actual/expected results, and image or video evidence in the corresponding cells.
- Added `shared/standards/UI-Design-Verification.md` and `shared/templates/UI-Project-Profile.md` so later projects adapt by supplying Figma URL, readable Inspect, website URL, viewport, and frame scope. The standard path reads Figma Inspect as the design oracle and inspects the running UI for observed values.
- Added `tools/playwright-ui` as a local Playwright runtime adapter. It opens a website at a requested viewport, captures a screenshot, and dumps observed DOM/CSS. It does not own expected results or Pass/Fail decisions.
- Added `ui-design-analyzer` and `ui-design-verifier` for Figma/design inspection and running-UI verification against that design oracle. Added `shared/templates/Design-Inventory.md`, `shared/templates/UI-Verification-Report.md`, `shared/checklists/UI-Verification-Review.md`, `workflows/ui-design-verification`, `/verify-ui-design`, and `scripts/export/validate_ui_verification.py`. Design facts use `DF-*`. Verification reuses `UI-*` when an inventory exists, otherwise uses `UV-*`. Visual expected results come from the design source. A default visual tolerance is not invented. `ui-test-generator` remains design-only and is optional in the verification workflow.
- Added database/SQL test packaging around existing `sql-validation`. Added `shared/templates/SQL-Validation.md`, `shared/checklists/SQL-Validation-Review.md`, `workflows/sql-validation-generation`, and `/generate-db-tests`. SQL rows use `SQL-*`, stay read-only by default, and must not invent schema. `testcase-generation` now runs `sql-validation` when a persistence outcome is stated or DB coverage is required.
- Added `performance-test-generator` and `security-test-generator` for performance and security test design. Added `shared/templates/Performance-Test.md`, `shared/templates/Security-Test.md`, matching review checklists, `workflows/performance-test-generation`, `workflows/security-test-generation`, `/generate-performance-tests`, and `/generate-security-tests`. Performance rows use `PERF-*` and must not invent thresholds. Security rows use `SEC-*` and must not invent controls or include exploit procedures.
- Added `acceptance-evidence` for packaging image and video evidence of executed defined test cases. Added `shared/templates/Acceptance-Evidence.md`, `shared/checklists/Acceptance-Evidence-Review.md`, `workflows/acceptance-evidence-packaging`, `/package-acceptance-evidence`, and `scripts/export/validate_acceptance_evidence.py`. Execution may be grouped by scenario, but every defined test case must still appear with its own evidence row.
- Added `smoke-test` for post-release smoke subset selection from the existing confirmed inventory. Added `shared/templates/Smoke-Test.md`, `shared/checklists/Smoke-Test-Review.md`, `workflows/smoke-test-selection`, and `/select-smoke-tests`. Smoke reuses current `TC-*` / `E2E-*` / `UI-*` / `API-*` IDs and does not rewrite the testcase suite.
- Added `e2e-test-generator` for actor-journey / end-to-end test design. Added `shared/templates/E2E-Test.md`, `shared/checklists/E2E-Test-Review.md`, `workflows/e2e-test-generation`, and `/generate-e2e-tests`. Real-project testcase generation now also produces e2e coverage when the source states a multi-step actor journey.
- Added `ui-test-generator` for Figma/design-based UI and visual test design, including checks for stated font size, color, spacing, layout, and designed states. Added `shared/templates/UI-Test.md` and `shared/checklists/UI-Test-Review.md`.
- Required reviews to list every requirement-versus-Figma/design gap when both sources are supplied, so QC can verify against both documents.
- Generated test case files are named after the FRS. When more than one version of the same FRS test case file is kept, each file carries the version, starting at `v1.0`. The dashboard reads every test-case workbook in those folders, not only files named `Test-Cases*.xlsx`.
- Changed the bug status vocabulary to `Open`, `In Progress`, `Ready to Test`, `Done` (Jira `Ready to Test` and `Done` map to the same names). No `BLOCKED` test status is added. The workbook gets a `Bug Tracking` sheet (one row per ticket) that drives the report counts, so a test case with several bugs counts each bug under its own priority and status; `Execution Date` and `Updated` are real date cells formatted `mm/dd/yyyy`.
- Added an optional `## Bug Tracking` table to `Test-Cases.md` (one row per linked ticket: `Bug ID`, `Type`, `Bug Priority`, `Bug Status`, `Jira Status`, `Updated`, `Note`) and `scripts/export/sync_bugs.py`, which reads the tickets from Jira and updates it. The workbook `Bug Priority` and `Bug Status` columns now follow this table. `record_execution.py` keeps the BUG ID already linked to a test case, so a case that passes after the fix still points to its ticket.
- Changed the QC dashboard bug count to the number of distinct `BUG ID` values instead of the number of test cases that carry a bug ID, so one bug linked to several test cases counts once.
- Added an optional append-only `## Execution History` table to `Test-Cases.md` (`Execution Date` as `mm/dd/yyyy`, `Test Case ID`, `Status`, `Build / Environment`, `BUG ID`, `Note`) so the Markdown file keeps every run. The test-case workbook gains an `Execution Date` column and shows the latest result of each case from that table; `scripts/export/record_execution.py` appends results and exports the workbook again. Changed the workbook columns after `Status` (`BUG ID`, `Bug Priority`, `Bug Status`, `Note` moved one column right).
- Completed the canonical QA knowledge library with 181 frozen articles across testing techniques, QA, API, database, and domain knowledge.
- Expanded the canonical skill library to 11 skills, including risk analysis, bug-report review, API test design, SQL validation, and test-data generation.
- Implemented the scripts foundation with 25 scripts across 8 groups for validation, knowledge, prompts, workflows, evaluation, export, utilities, and roadmap automation.
- Added platform adapters for ChatGPT, Claude, and Cursor.
- Added platform-specific runtime instructions, mappings, installation guidance, and validation assets for the supported adapter baseline.

### Changed

- UI design verification now uses a standard Figma Inspect architecture. New projects adapt by filling `UI-Project-Profile.md` rather than adding a skill, workflow, or project-specific oracle model. Demo workarounds and screenshot sampling are not the standard path when Inspect is readable.
- Acceptance evidence for a defined case is a screenshot or a video. Both are required only when the project explicitly asks for both. Use a video when a still image cannot show the asserted behavior clearly, such as navigation from one screen to another, searching a value, loading, reload, or rapid/timed interaction.
- Completed repository alignment and canonical ownership review across skills, workflows, knowledge, scripts, and adapters.
- Standardized regression ownership on `regression-impact`; `regression-analyzer` remains intentionally excluded to avoid overlapping canonical ownership.
- Validated source-priority, capability-routing, workflow orchestration, missing-input handling, and no-fabrication behavior across supported platform adapters.
- Synchronized repository roadmap/status surfaces through the Phase 13 frozen baseline.
- Updated the root README to describe the implemented Phase 13 repository state rather than earlier planned scope.

### Validation

- Phase 10 — Knowledge Library Completion: Frozen (`181/181` articles).
- Phase 11 — Skill Library Expansion: Frozen (`5/5` expansion skills; `11` canonical skills total).
- Phase 12 — Scripts Implementation: Frozen (`8/8` script groups; `25` scripts total).
- Phase 13 — Platform Integration: Frozen (`3/3` adapters).
- ChatGPT, Claude, and Cursor passed platform-specific runtime smoke validation and final cross-platform review.

### Framework Status

- Phase 1 — Framework Foundation: Completed
- Phase 2 — Shared Standards and Foundations: Completed
- Phase 3 — Workflow Library: Completed
- Phase 4 — Skill Library Foundation: Completed
- Phase 5 — Knowledge Foundation: Completed
- Phase 6 — Examples and End-to-End Validation: Completed
- Phase 7 — Framework Integration and Validation: Completed
- Phase 8 — Datasets and Evaluation: Frozen
- Phase 9 — Repository Completion and Alignment: Completed
- Phase 10 — Knowledge Library Completion: Frozen
- Phase 11 — Skill Library Expansion: Frozen
- Phase 12 — Scripts Implementation: Frozen
- Phase 13 — Platform Integration: Frozen

### Notes

- No Phase 14 scope is defined by this alignment entry.
- `VERSION` and `manifest.json` remain at `1.0.0`; a future version change should be made through an explicit release/versioning decision.

---

## [1.0.0] - 2026-08-12

### Added

- Established the QA-AI framework architecture and core concepts.
- Added shared standards, templates, checklists, prompt patterns, and glossaries.
- Added the initial reusable QA skill library.
- Added reusable QA workflow definitions.
- Established the QA knowledge-library architecture and testing-technique knowledge base.
- Added standalone and end-to-end QA examples.
- Added controlled requirement datasets and golden reference outputs.
- Added artifact-quality evaluation criteria, rubrics, and scoring definitions.
- Added baseline, cross-platform, and regression benchmark definitions.
- Added reusable API, database, UI, and domain fixture models.

### Changed

- Synchronized the implementation roadmap with the repository state available at the time.
- Updated the root README to reflect the framework architecture and implementation status available at the time.

### Framework Status At Baseline Creation

- Phase 1 — Framework Foundation: Completed
- Phase 2 — Shared Standards and Foundations: Completed
- Phase 3 — Workflow Library: Completed
- Phase 4 — Skill Library Foundation: Completed
- Phase 5 — Knowledge Foundation: Completed
- Phase 6 — Examples and End-to-End Validation: Completed
- Phase 7 — Framework Integration and Validation: Completed
- Phase 8 — Datasets and Evaluation: Frozen
- Phase 9 — Repository Completion and Alignment: In Progress

### Notes

This entry establishes the initial repository-level changelog baseline.

Earlier framework development was performed incrementally before repository-level changelog tracking was introduced. The entries above summarize the framework state represented by version `1.0.0` rather than reconstructing undocumented historical releases.