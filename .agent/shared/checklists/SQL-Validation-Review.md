# SQL Validation Review Checklist

## Purpose

The `SQL-Validation-Review` checklist defines the validation criteria for assessing structured database/SQL validation artifacts.

Its purpose is to ensure that SQL checks start from a QA assertion, use authoritative or explicitly placeholder schema, remain read-only by default, and stay traceable.

This checklist defines **what should be validated**. It does not define **how SQL validations are created or executed**.

---

## Scope

This checklist applies to structured SQL validation artifacts produced by QA engineers or AI capabilities.

---

## How To Use

Apply this checklist after the SQL validation artifact has been completed.

- Verify all **MUST** criteria.
- Evaluate **SHOULD** criteria where applicable.
- Record review findings.
- Determine the final review result.

---

## Validation Categories

### 1. Canonical Format

| Validation Criteria | Level |
|---|:---:|
| `## SQL Validations` contains exactly one canonical inventory table. | MUST |
| Every executable `SQL-*` appears exactly once as a table row. | MUST |
| The table uses the 10 canonical columns in the required order. | MUST |
| No `### SQL-*` or section-per-validation rendering is used. | MUST |

### 2. Source Grounding and Safety

| Validation Criteria | Level |
|---|:---:|
| Each executable SQL check starts from a clear QA assertion. | MUST |
| Schema references are authoritative or explicitly marked as placeholders. | MUST |
| Tables, columns, keys, and relationships are not invented. | MUST |
| Default validation is read-only. | MUST |
| Destructive `DELETE`, `DROP`, `TRUNCATE`, or uncontrolled `UPDATE` is not proposed as routine validation. | MUST |
| Sensitive data exposure is minimized. | MUST |

### 3. Executability

| Validation Criteria | Level |
|---|:---:|
| Query filters identify the intended test data deterministically. | MUST |
| Expected row count, value, or relationship is measurable. | MUST |
| Null, duplicate, and cardinality behavior are considered where relevant. | SHOULD |
| Transaction or timing assumptions are visible when relevant. | MUST |
| Clarification-dependent mappings stay outside executable rows. | MUST |

### 4. Traceability and Counts

| Validation Criteria | Level |
|---|:---:|
| Traceability cites the requirement, rule, test case, or API behavior that justifies the check. | MUST |
| Reported SQL counts reconcile with actual unique `SQL-*` rows. | MUST |

---

## Acceptance Criteria

| Review Result | Criteria |
|---|---|
| **PASS** | All **MUST** criteria are satisfied. No critical review findings remain unresolved. |
| **FAIL** | One or more **MUST** criteria are not satisfied, including invented schema, mutating SQL, or missing defined assertions. |

---

## Common Review Findings

| Category | Typical Findings |
|---|---|
| Source Grounding | A table name added without schema evidence |
| Safety | A validation uses `DELETE` to reset data |
| Executability | Expected result does not state row count or value |
| Format | Section-per-validation rendering instead of one `SQL-*` table |

---

## References

- `skills/sql-validation/README.md`
- `shared/templates/SQL-Validation.md`
- `shared/knowledge/database/Database-Test-Strategy.md`
