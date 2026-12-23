# SQL Validation

## Purpose

This template provides a structured approach for creating executable database/SQL validations from authoritative persistence outcomes and known schema context.

Its purpose is to define **how a stated data assertion should be verified**, without inventing tables, columns, or mutating SQL.

---

## When to Use

Use this template when:

- UI/API behavior has a persistence side effect that needs database verification.
- Data integrity, relationships, uniqueness, or before/after state must be checked.
- A test case requires explicit SQL validation guidance.
- Schema is missing and the gap must stay visible rather than invented.

---

## Canonical Output Format

SQL validation documents use a **hybrid + table-oriented format**:

- suite-level context remains section-based;
- the complete executable SQL inventory **MUST be represented by one canonical Markdown table** under `## SQL Validations`;
- each executable SQL validation **MUST occupy one row** in that canonical table;
- shared setup, schema notes, execution notes, open questions, and coverage summary remain sections when appropriate.

The canonical SQL inventory **MUST NOT** be rendered as section-per-validation content such as `### SQL-001`.

---

## File Name

The canonical SQL validation artifact is named `SQL-Validations.md`.

When more than one SQL validation file is kept for the same source, each file carries a version suffix starting at `v1.0`: `SQL-Validations-v1.0.md`.

---

## Template Structure

```text
# SQL Validations

## SQL Validation Suite Summary

## Data Source / Authority

## Shared Preconditions / Environment

## SQL Validations
    → one canonical SQL table containing all executable SQL-* rows

## Shared Test Data / Dependencies

## Execution Notes

## Open Questions

## Coverage Summary
```

---

## Canonical SQL Validation Table

| SQL Validation ID | QA Assertion | Data Source | Preconditions / Setup | Query / Query Pattern | Parameters | Expected Result | Safety Notes | Priority | Traceability |
|---|---|---|---|---|---|---|---|---|---|
| SQL-001 | <persistence fact to prove> | <known table/view or placeholder> | <setup> | <read-only SQL or logical query pattern> | <stable identifiers> | <row/value/relationship expectation> | <read-only / masking notes> | High / Medium / Low | <REQ / BR / TC / API IDs> |

### Mandatory Representation Rules

1. `## SQL Validations` **MUST contain one canonical Markdown table for the executable SQL inventory**.
2. Every executable `SQL-*` **MUST appear as a row in that table**.
3. Do **not** create `### SQL-*` or equivalent section-per-validation representations in canonical output.
4. The `Query / Query Pattern` cell **MUST** be read-only by default. Destructive `DELETE`, `DROP`, `TRUNCATE`, or uncontrolled `UPDATE` **MUST NOT** be used as routine validation.
5. When exact schema is unavailable, use placeholders such as `<table>` or a logical query description. Do **not** invent table or column names.
6. Clarification-dependent mappings without an authoritative oracle **MUST NOT be promoted into executable `SQL-*` rows**.

### Column Rules

| Column | Requirement |
|---|---|
| SQL Validation ID | Stable unique identifier, e.g. `SQL-001`. |
| QA Assertion | Persistence fact that must be proven. |
| Data Source | Known table, view, entity, or explicit placeholder. |
| Preconditions / Setup | Required record or state. |
| Query / Query Pattern | Read-only SQL or logical query pattern. |
| Parameters | Stable identifiers or test values. |
| Expected Result | Verifiable row, value, or relationship expectation. |
| Safety Notes | Environment, masking, and read-only restrictions. |
| Priority | Execution/design priority preserved from risk or project context. |
| Traceability | Requirement, rule, test case, or API references that justify the check. |

---

## Writing Guidelines

- Start from the QA assertion, not from an arbitrary query.
- Prefer the least invasive read-only check that can prove the assertion.
- Keep missing schema as an open question or placeholder.
- Minimize sensitive data exposure.

---

## Expected Output

A completed SQL validation artifact should:

- list every executable SQL check in one canonical table;
- keep invented schema out of executable rows;
- trace each check to a persistence assertion;
- support read-only execution without mutating test or production data.

---

## Validation

Before delivery, verify that:

- every executable `SQL-*` appears exactly once;
- schema references are authoritative or explicitly marked as placeholders;
- queries are read-only by default;
- the defined-case count equals unique `SQL-*` rows;
- clarification-dependent mappings remain open questions.

---

## Related Templates

- `TestCase.md`
- `E2E-Test.md`
