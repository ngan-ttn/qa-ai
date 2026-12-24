# Canonical Output Discipline

Canonical templates under `shared/templates/` are mandatory contracts, not optional examples.

## Coverage Review

Apply `coverage-status.md` for sufficiency semantics (`Covered`, `Weakly Covered`, `Gap`, `Blocked`).

When both a requirement and Figma/design are supplied, list every gap between them in the review. Do not silently choose one source; QC verifies against both documents.

## Test Cases

Follow `shared/templates/TestCase.md`:

- executable `TC-*` inventory is **one** canonical Markdown table under `## Test Cases`;
- do not render section-per-testcase blocks such as `### TC-*`;
- do not use separate per-testcase steps tables;
- ordered steps stay inside the `Test Steps` cell using numbered text separated by `<br>`;
- clarification-dependent / Blocked items without an authoritative oracle must not become executable `TC-*` rows.

## Design Inventory

Follow `shared/templates/Design-Inventory.md`:

- design-fact inventory is **one** canonical Markdown table under `## Design Facts`;
- classification is `Confirmed` or `Unknown`;
- unread visual values must not be invented from the running application;
- when Figma Inspect is readable, record Inspect values and node identity;
- if Figma exists but Inspect cannot be read, keep unread values `Unknown`.

## UI Project Profile

Follow `shared/templates/UI-Project-Profile.md`:

- record Project ID, Figma URL, Inspect Access, Website URL, Viewport, Frame Scope, Screen ID, and Environment;
- Inspect Access is `Readable` or `Blocked`;
- do not store secrets;
- a new project adapts by filling this profile rather than creating a new skill or oracle model.

## Design Baseline

Follow `shared/templates/Design-Baseline.md`:

- record baseline identity, approval status, inventory path/checksum, UI suite path, frame, screen, viewport, and screenshot reference;
- AI may write `Review` and must not write `Approved`;
- regression execution requires `Approval Status` = `Approved`.

## UI Verification Report

Follow `shared/templates/UI-Verification-Report.md`:

- verification inventory is **one** canonical Markdown table under `## Verification Results`;
- reuse `UI-*` when a UI inventory is in scope, otherwise use `UV-*`;
- status is `Pass`, `Fail`, or `Blocked`;
- Pass and Fail rows must include evidence;
- do not invent a default visual tolerance;
- compare observed running-UI inspect values with Confirmed Figma Inspect values;
- if Figma exists but Inspect cannot be read, stop affected checks at `Blocked`;
- Markdown is the official QA source; JSON is runtime, mapping, and execution only;
- approved `UI-Tests.md` is the UI assertion oracle; expected values stay grounded in Figma Inspect;
- a QC-approved baseline screenshot is the expected image for visual comparison and does not replace unread Inspect values;
- do not use website CSS/text or a prior DevTools measurement as the Playwright oracle;
- do not invent tolerance, mask, or severity.

## UI Tests

Follow `shared/templates/UI-Test.md`:

- executable `UI-*` inventory is **one** canonical Markdown table under `## UI Tests`;
- do not render section-per-test blocks such as `### UI-*`;
- visual expected results such as font size, color, spacing, and layout must come from Figma or another authoritative design source;
- clarification-dependent visual checks without an authoritative oracle must not become executable `UI-*` rows.

## E2E Tests

Follow `shared/templates/E2E-Test.md`:

- executable `E2E-*` inventory is **one** canonical Markdown table under `## E2E Tests`;
- do not render section-per-test blocks such as `### E2E-*`;
- journey steps and outcomes must come from an authoritative actor-journey source;
- clarification-dependent journeys without an authoritative oracle must not become executable `E2E-*` rows.

## Performance Tests

Follow `shared/templates/Performance-Test.md`:

- executable `PERF-*` inventory is **one** canonical Markdown table under `## Performance Tests`;
- do not render section-per-test blocks such as `### PERF-*`;
- thresholds and workloads must come from an authoritative performance source;
- clarification-dependent objectives without an authoritative oracle must not become executable `PERF-*` rows.

## Security Tests

Follow `shared/templates/Security-Test.md`:

- executable `SEC-*` inventory is **one** canonical Markdown table under `## Security Tests`;
- do not render section-per-test blocks such as `### SEC-*`;
- controls and roles must come from an authoritative security source;
- steps must describe verification and must not include exploit procedures;
- clarification-dependent controls without an authoritative oracle must not become executable `SEC-*` rows.

## SQL Validations

Follow `shared/templates/SQL-Validation.md`:

- executable `SQL-*` inventory is **one** canonical Markdown table under `## SQL Validations`;
- do not render section-per-validation blocks such as `### SQL-*`;
- schema must come from an authoritative data source or remain an explicit placeholder;
- default checks are read-only;
- clarification-dependent mappings without an authoritative schema must not become executable `SQL-*` rows.

## Smoke Test Scope

Follow `shared/templates/Smoke-Test.md`:

- smoke inventory is **one** canonical Markdown table of existing test IDs;
- reuse current `TC-*`, `E2E-*`, `UI-*`, or `API-*` IDs;
- do not rewrite the testcase suite or invent new smoke expected results;
- do not select smoke scope by percentage or target count.

## Acceptance Evidence

Follow `shared/templates/Acceptance-Evidence.md`:

- evidence inventory is **one** canonical Markdown table with one row per defined test case;
- reuse current `TC-*`, `E2E-*`, `UI-*`, or `API-*` IDs;
- execution may be grouped by scenario, but every defined case must still appear;
- a case needs a screenshot or a video; use video when a still cannot show the asserted behavior clearly;
- do not fabricate screenshots, videos, or file paths;
- do not treat smoke scope or a scenario sample as full acceptance coverage.

## Business Rules and Scenarios

- Business rule inventory follows `shared/templates/Business-Rule.md` table columns.
- Scenario inventory follows `shared/templates/Scenario.md` table columns.
- Do not replace the canonical inventory table with section-per-item rendering.

## Regression Analysis

Follow `shared/templates/Regression.md` and distinguish:

1. `Minimum / Release-Gate Regression`
2. `Recommended Regression`
3. `Full Changed-Feature Verification`

Do not choose scope tiers by target percentages or fixed testcase counts.
When both Minimum and Recommended are present, Recommended must be a justified superset of Minimum.
Selected scenario/testcase IDs in any tier must exist in the supplied coverage artifacts.

## Markdown Table Integrity

Before delivery, validate every Markdown table in the artifact:

- header row, separator row, and every data row MUST contain the same number of cells;
- every column boundary MUST be represented by a pipe character; never concatenate adjacent column labels into one header cell;
- use the exact canonical column names and order required by the owning template;
- the separator row MUST contain one valid separator cell per header cell;
- ordered steps may use HTML line breaks inside a cell, but MUST NOT create nested tables or extra inventory rows;
- if a table is malformed, correct it before delivery; do not treat a malformed table as acceptable because meaning can be inferred.

## Count Reconciliation

Every reported total, subtotal, percentage, ID range, coverage count, and regression-tier count must reconcile with actual unique generated/referenced IDs before delivery. A canonical-format or aggregate-count mismatch is a validation failure.
