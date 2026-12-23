# E2E Test

## Purpose

This template provides a structured approach for creating executable end-to-end tests from authoritative actor journeys.

Its purpose is to define **how a multi-step business goal should be verified** across the screens, features, or systems the source actually places in that journey.

---

## When to Use

Use this template when:

- Writing e2e tests for a real project in addition to feature-level test cases.
- Verifying an actor goal that crosses multiple confirmed steps, screens, or features.
- Covering stated main, alternate, and exception journey paths.
- Recording journey coverage that atomic `TC-*` cases do not themselves prove.

---

## Canonical Output Format

E2E test documents use a **hybrid + table-oriented format**:

- suite-level context remains section-based;
- the complete executable e2e inventory **MUST be represented by one canonical Markdown table** under `## E2E Tests`;
- each executable e2e test **MUST occupy one row** in that canonical table;
- shared setup, journey notes, execution notes, open questions, and coverage summary remain sections when appropriate.

The canonical e2e inventory **MUST NOT** be rendered as section-per-test content such as `### E2E-001`. A document is not compliant merely because each e2e section contains its own table.

---

## File Name

The canonical e2e artifact is named `E2E-Tests.md`.

When more than one e2e file is kept for the same source, each file carries a version suffix starting at `v1.0`: `E2E-Tests-v1.0.md`, `E2E-Tests-v1.1.md`.

---

## Template Structure

```text
# E2E Tests

## E2E Test Suite Summary

## Journey Source / Authority

## Shared Preconditions / Environment

## E2E Tests
    → one canonical e2e table containing all executable E2E-* rows

## Shared Test Data / Dependencies

## Execution Notes

## Open Questions

## Coverage Summary
```

---

## Canonical E2E Test Table

| E2E Test ID | Journey / Flow | Actor | Systems / Screens | Preconditions / Setup | Test Steps | Test Data | Expected Result | Priority | Traceability |
|---|---|---|---|---|---|---|---|---|---|
| E2E-001 | <actor goal / main path> | <actor> | <screens, features, or systems stated by the source> | <setup> | 1. <step><br>2. <step> | <logical data> | <observable journey outcome> | High / Medium / Low | <REQ / AC / BR / SC / TC IDs> |
| E2E-002 | <alternate or exception path> | <actor> | <screens, features, or systems stated by the source> | <setup> | 1. <step><br>2. <step> | <logical data> | <observable journey outcome> | High / Medium / Low | <REQ / AC / BR / SC / TC IDs> |

### Mandatory Representation Rules

1. `## E2E Tests` **MUST contain one canonical Markdown table for the executable e2e inventory**.
2. Every executable `E2E-*` **MUST appear as a row in that table**.
3. Do **not** create `### E2E-*` or equivalent section-per-test representations in canonical output.
4. Do **not** create a separate steps table for each e2e test.
5. Ordered steps **MUST be written inside the `Test Steps` cell** using numbered text separated by `<br>`.
6. The `Expected Result` cell **MUST contain the authoritative observable journey outcome**.
7. Shared preconditions may be defined once in supporting sections and referenced from rows, but case-specific setup **MUST remain visible in the applicable row**.
8. Clarification-dependent journeys without an authoritative oracle **MUST NOT be promoted into executable `E2E-*` rows**.
9. Additional summary or traceability tables may supplement the artifact, but **MUST NOT duplicate the e2e inventory in another representation**.

### Column Rules

| Column | Requirement |
|---|---|
| E2E Test ID | Stable unique identifier, e.g. `E2E-001`. |
| Journey / Flow | Actor goal and path under test, such as the main success path or a stated exception. |
| Actor | User, role, or external party whose goal the journey verifies. |
| Systems / Screens | Screens, features, or systems the source places in the journey. Do not invent integrations. |
| Preconditions / Setup | Required state, role, data, and environment conditions grounded in the source. |
| Test Steps | Ordered executable steps. Use `<br>` between numbered steps inside the Markdown table cell. |
| Test Data | Logical data needs or supplied test-data references. Do not invent business-valid values when constraints are unknown. |
| Expected Result | Observable journey outcome grounded in the requirement or another authoritative source. |
| Priority | Execution/design priority preserved from risk or project context. |
| Traceability | Requirement, rule, scenario, and supporting atomic-case references that justify the journey. |

---

## Section Descriptions

| Section | Description |
|---|---|
| E2E Test Suite Summary | Overview of the actor journeys and outcomes covered. |
| Journey Source / Authority | Identify requirement, design, and existing coverage sources. List every journey gap between a requirement and Figma/design when both are supplied. |
| Shared Preconditions / Environment | Setup that applies to many e2e tests. |
| E2E Tests | Maintain the **single canonical executable e2e inventory** in table form. |
| Shared Test Data / Dependencies | Reusable accounts, data, or environments needed by multiple journeys. |
| Execution Notes | Observability notes the source supports. Do not invent a tool, API, or store. |
| Open Questions | Unstated handoffs, postconditions, or source conflicts. |
| Coverage Summary | Summarize journey coverage, referenced atomic cases, and known gaps. |

---

## Writing Guidelines

When creating e2e tests:

- Verify one primary actor journey per test whenever practical.
- Trace every executable row to an authoritative journey source.
- Keep steps at the source's abstraction level.
- Reference existing `TC-*` / `SC-*` / `UI-*` IDs when they support a journey step; do not copy every atomic case into the e2e inventory.
- Do not invent systems, APIs, databases, notifications, or postconditions.
- Do not treat an isolated rule as an e2e journey.
- Keep unstated handoffs and unknown outcomes in Open Questions.
- Use `<br>` for multiple ordered steps in a table cell.
- When a requirement and Figma/design both exist, list every gap between them. Do not silently choose one source.

---

## Expected Output

A completed e2e test document should:

- Provide executable journey verification procedures.
- Cover stated actor goals that have an authoritative oracle.
- Make requirement and supporting-case traceability easy to scan.
- Remain distinct from the atomic `TC-*` inventory.
- Contain exactly one canonical e2e inventory representation.

---

## Validation

Before delivery, verify that:

- `## E2E Tests` contains the canonical Markdown table;
- every executable `E2E-*` appears exactly once in the canonical inventory;
- no `### E2E-*` or equivalent section-per-test representation exists;
- numbered steps use `<br>` inside the `Test Steps` cell;
- each expected result is observable and source-grounded;
- journeys, systems, and postconditions are not invented;
- clarification-dependent journeys without an authoritative oracle are excluded from executable rows;
- supporting tables do not duplicate the canonical e2e inventory;
- reported e2e counts reconcile with actual unique `E2E-*` rows.

If any mandatory representation rule fails, the artifact is **not canonical-format compliant** and must be corrected before delivery.

---

## Related Templates

- `TestCase.md`
- `Scenario.md`
- `UI-Test.md`
- `Requirement-Analysis.md`
- `Regression.md`
