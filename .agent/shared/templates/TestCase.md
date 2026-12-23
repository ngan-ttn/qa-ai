# Test Case

## Purpose

This template provides a structured approach for creating detailed and executable test cases based on approved test scenarios.

Its purpose is to define **how a feature should be verified**, ensuring that testing is consistent, repeatable, reviewable, and traceable to the original requirements, rules, and scenarios.

---

## When to Use

Use this template when:

- Translating approved test scenarios into executable tests.
- Preparing functional, integration, system, or acceptance testing.
- Building manual or automated test suites.
- Documenting verification procedures for software validation.
- Preparing test cases for spreadsheet or test-management export.

---

## Canonical Output Format

Test case documents use a **hybrid + table-oriented format**:

- suite-level context remains section-based;
- the complete executable test case inventory **MUST be represented by one canonical Markdown table** under `## Test Cases`;
- each executable test case **MUST occupy one row** in that canonical table;
- shared data/dependency notes, execution notes, open questions, and coverage summary remain sections when appropriate.

The canonical test case inventory **MUST NOT** be rendered as section-per-testcase content such as `### TC-001`, `### TC-002`, or repeated per-testcase metadata/step sections. A document is not compliant merely because each testcase section contains its own table.

The table is the canonical representation of individual test cases because it supports Manual QC review, execution tracking, filtering, traceability, comparison, and downstream export.

Supporting sections may explain shared context, but they **MUST NOT replace, duplicate, or fragment** the canonical testcase table.

## File Name

A generated test case file is named after the FRS (requirement source) it was written from: the FRS file name without its extension.

- One version: `<FRS>.md`. The export workbook uses the same stem, `<FRS>.xlsx`.
- More than one version kept for the same FRS: every file of that set carries the version, starting at `v1.0`: `<FRS>-v1.0.md`, `<FRS>-v1.1.md`, and so on. The first file is renamed to `v1.0` when the second version is kept.
- The version is the version of the test case file. It is not the requirement revision id unless the user names that version.
- Example: FRS `KAN-9.md` with one test case file is `KAN-9.md`. A second kept version makes the set `KAN-9-v1.0.md` and `KAN-9-v1.1.md`.

The document content still follows this template. The file name does not change the canonical sections or the test case table.

---

## Template Structure

```text
# Test Cases

## Test Suite Summary

## Shared Preconditions / Environment

## Test Cases
    → one canonical testcase table containing all executable TC-* rows

## Shared Test Data / Dependencies

## Execution Notes

## Open Questions

## Coverage Summary

## Execution History
    → optional; added when the cases are first executed; one append-only table

## Bug Tracking
    → optional; one row per linked ticket (Bug, Task, Story, ...); kept in step with Jira
```

---

## Canonical Test Case Table

| Test Case ID | Module / Function | Scenario ID | Test Case Title | Preconditions / Setup | Test Steps | Test Data | Expected Result | Priority | Traceability |
|---|---|---|---|---|---|---|---|---|---|
| TC-001 | <module> | SC-001 | <single test objective> | <role/state/setup> | 1. <step><br>2. <step><br>3. <step> | <logical data or reference> | <observable expected result> | High / Medium / Low | <REQ/AC/BR/Risk IDs> |
| TC-002 | <module> | SC-002 | <single test objective> | <case-specific setup or shared setup reference> | 1. <step><br>2. <step><br>3. <step> | <logical data or reference> | <observable expected result> | High / Medium / Low | <REQ/AC/BR/Risk IDs> |

### Mandatory Representation Rules

1. `## Test Cases` **MUST contain one canonical Markdown table for the executable testcase inventory**.
2. Every executable `TC-*` **MUST appear as a row in that table**.
3. Do **not** create `### TC-*` or equivalent section-per-testcase representations in canonical output.
4. Do **not** create a separate steps table for each testcase.
5. Ordered steps **MUST be written inside the `Test Steps` cell** using numbered text separated by `<br>`.
6. The `Expected Result` cell **MUST contain the authoritative observable outcome for that testcase**. Where multiple step-level observations are necessary, keep them concise and aligned to the numbered steps using `<br>`.
7. Shared preconditions or data may be defined once in supporting sections and referenced from rows, but case-specific setup/data **MUST remain visible in the applicable row**.
8. Clarification-dependent items without an authoritative oracle **MUST NOT be promoted into executable `TC-*` rows**.
9. Additional summary or traceability tables may supplement the artifact, but **MUST NOT duplicate the testcase inventory in another representation**.

### Column Rules

| Column | Requirement |
|---|---|
| Test Case ID | Stable unique identifier, e.g. `TC-001`. |
| Module / Function | Functional area for grouping, filtering, and execution tracking. |
| Scenario ID | Upstream scenario identifier; multiple IDs only when the case legitimately covers a shared objective. |
| Test Case Title | Concise title with one primary verification objective. |
| Preconditions / Setup | Actor/role, required state, setup, dependencies, and required pre-existing data. |
| Test Steps | Ordered executable steps. Use `<br>` between numbered steps inside the Markdown table cell. |
| Test Data | Concrete supplied data or logical data requirement/reference. Do not fabricate business-valid values when unknown. |
| Expected Result | Observable and measurable expected behavior grounded in authoritative requirements/rules. |
| Priority | Execution/design priority preserved from scenario/risk context. |
| Traceability | Requirement, acceptance criterion, business rule, and risk references needed to justify the case. |

---

## Execution History

The Markdown test case file is the source of truth for execution results and keeps every run. Results are **not** written into the canonical test case table, which stays one row per `TC-*` with the 10 columns above. They are appended to one optional table under `## Execution History`, placed after `## Coverage Summary`:

| Execution Date | Test Case ID | Status | Build / Environment | BUG ID | Note |
|---|---|---|---|---|---|
| 12/22/2026 | TC-001 | PASS | <build, browser, device> |  | <what was observed> |
| 12/23/2026 | TC-001 | FAIL | <build, browser, device> | <BUG-ID> | <what was observed> |

Rules:

1. One row per test case per run. Rows are only **appended**; an earlier row is never edited or deleted. A wrong entry is corrected by a new row with a note.
2. `Execution Date` uses `mm/dd/yyyy` (two-digit month and day, four-digit year), for example `12/22/2026`. It is the date the case was executed.
3. `Test Case ID` MUST exist in the canonical table. `Status` is `PASS`, `FAIL`, `NOT RUN`, or `PENDING`. `PENDING` is a case that is started but not finished or not run on every required browser/environment.
4. `Build / Environment` records the build under test and the browser, device, or setup, so that a result can be repeated and compared.
5. `BUG ID` is the key of the ticket that explains a `FAIL`, blocked, or `PENDING` case (a Bug, Task, or Story; several keys are separated by `; `). Once a case is linked to a ticket, **the key stays**: a later run of the same case keeps the key even when it passes after the fix, so the link is never lost. `Note` records the observation or the reason for the status. A `|` inside a cell is written as `\|`.
6. The **current result** of a test case is its latest row: the newest `Execution Date`, and for the same date the row that comes later in the table. A case without a row is `NOT RUN`. The history table does not repeat test case content, so it does not duplicate the inventory.
7. Generating, regenerating, or reviewing test cases MUST preserve this section unchanged. If a test case is removed, its history rows stay as the record of what was run.
8. An export reads the current result of each case from this section (see `shared/standards/Export.md`). Do not keep results anywhere else.

`scripts/export/record_execution.py` appends rows (it copies the `BUG ID` of the previous latest row when a new result does not name one) and exports the workbook again.

---

## Bug Tracking

Priority and status belong to the ticket, not to a run, so they are kept once per ticket in one optional table under `## Bug Tracking`, placed after `## Execution History`:

| Bug ID | Type | Bug Priority | Bug Status | Jira Status | Updated | Note |
|---|---|---|---|---|---|---|
| <BUG-ID> | Bug | Low | Open | To Do | 12/22/2026 | <short remark> |

Rules:

1. One row per ticket key used in the `BUG ID` column of `## Execution History`. A key appears once, however many test cases or runs mention it. The ticket may be a Bug, Task, Story, or another issue type; `Type` records which.
2. `Bug Priority` is `Critical`, `High`, `Medium`, or `Low`. `Bug Status` is `Open`, `In Progress`, `Ready to Test`, or `Done`. Either may be empty until it is synced.
3. `Jira Status` is the status as written on the tracker. `Bug Status` is derived from it (`To Do`, `Waiting to Confirm`, `Reopened` -> `Open`; `In Progress`, `In Review` -> `In Progress`; `Ready to Test` -> `Ready to Test`; `Done` -> `Done`); a tracker status outside this table leaves `Bug Status` empty instead of guessing.
4. `Updated` is the `mm/dd/yyyy` date on which the row last changed. `Note` is free text and is kept when the row is synced.
5. Rows are not deleted, so a fixed ticket stays visible. When a ticket changes status, its row changes; the history of test runs is not touched.
6. `scripts/export/sync_bugs.py` reads the tickets from Jira and updates this table, then exports the workbook again. The workbook columns `Bug Priority` and `Bug Status` are read from this table through the `BUG ID` of the latest row of each case (the first key when there are several).

---

## Section Descriptions

| Section | Description |
|---|---|
| Test Suite Summary | Provide an overview of the feature, module, or business process covered by the test cases. |
| Shared Preconditions / Environment | Record setup that applies to many cases without repeating unnecessary text in every row. Case-specific setup still belongs in the table. |
| Test Cases | Maintain the **single canonical executable testcase inventory** in table form. |
| Shared Test Data / Dependencies | Describe reusable accounts, datasets, configurations, environments, systems, APIs, or services needed by multiple cases. |
| Execution Notes | Record important execution considerations or limitations. |
| Open Questions | Record unresolved behavior that prevents an authoritative expected result. |
| Coverage Summary | Summarize scenario/rule coverage and known gaps. |
| Execution History | Optional append-only record of every execution (date, test case, status, build/environment, bug, note). Defined above. |
| Bug Tracking | Optional one-row-per-ticket table with type, priority, status, Jira status, and last update. Defined above. |

---

## Writing Guidelines

When creating test cases:

- Verify one logical behavior per test case whenever practical.
- Keep each test case independent and repeatable.
- Define expected results that are clear, measurable, and source-grounded.
- Use realistic and maintainable test data when supplied or authorized.
- Avoid combining multiple unrelated objectives into one row.
- Ensure every test case traces back to an originating scenario and authoritative behavior.
- Keep unresolved expected behavior out of executable cases or mark the item clarification-dependent outside the authoritative table.
- Use `<br>` for multiple ordered steps in a table cell; do not create nested Markdown tables inside a testcase row.
- Do not use section-per-testcase formatting as an alternate canonical representation.

---

## Expected Output

A completed test case document should:

- Provide executable verification procedures.
- Cover all approved test scenarios that have sufficiently defined expected behavior.
- Clearly define observable outcomes.
- Support repeatable manual or automated execution.
- Make scenario-to-testcase and requirement/rule traceability easy to scan.
- Be straightforward to export into spreadsheet or test-management formats.
- Contain exactly one canonical testcase inventory representation rather than duplicating the same `TC-*` content across sections and tables.

---

## Validation

Before delivery, verify that:

- `## Test Cases` contains the canonical Markdown table;
- every executable `TC-*` appears exactly once in the canonical testcase inventory;
- no `### TC-*` or equivalent section-per-testcase representation exists;
- no testcase has a separate nested/per-item steps table;
- numbered steps use `<br>` inside the `Test Steps` cell;
- each expected result is observable and source-grounded;
- each executable testcase traces to at least one approved scenario;
- clarification-dependent behavior without an authoritative oracle is excluded from executable rows;
- shared sections do not hide required case-specific setup or data;
- supporting tables do not duplicate the canonical testcase inventory;
- when `## Execution History` exists, its headers are exactly `Execution Date`, `Test Case ID`, `Status`, `Build / Environment`, `BUG ID`, `Note`; every date is a real `mm/dd/yyyy` date; every `Test Case ID` exists in the canonical table; every status is `PASS`, `FAIL`, `NOT RUN`, or `PENDING`; and no earlier row was changed or removed;
- when `## Bug Tracking` exists, its headers are exactly `Bug ID`, `Type`, `Bug Priority`, `Bug Status`, `Jira Status`, `Updated`, `Note`; every `Bug ID` appears once; priority and status use the allowed values; `Updated` is a real `mm/dd/yyyy` date; and every `BUG ID` used in `## Execution History` has a row.

If any mandatory representation rule fails, the artifact is **not canonical-format compliant** and must be corrected before delivery.

---

## Best Practices

- Write concise and descriptive test case titles.
- Design test cases to be independent whenever possible.
- Separate positive, negative, boundary, state, permission, and exception objectives.
- Minimize redundant cases.
- Keep shared setup in shared sections when that improves readability, but never hide case-specific preconditions.
- Review coverage before execution.
- Update test cases whenever related requirements change.

---

## Related Templates

- `Requirement-Analysis.md`
- `Business-Rule.md`
- `Risk-Analysis.md`
- `Scenario.md`
- `Bug-Report.md`
- `UI-Test.md`
- `E2E-Test.md`
- `Smoke-Test.md`
- `Regression.md`
