# Security Test

## Purpose

This template provides a structured approach for creating executable security tests from authoritative security requirements, roles, and stated controls.

Its purpose is to define **how a stated security control should be verified**, without inventing controls, roles, or exploit procedures.

---

## When to Use

Use this template when:

- Writing security tests from stated authentication, authorization, session, data-protection, or abuse-control requirements.
- Covering unauthorized, invalid, or cross-role access that the source places in scope.
- Expanding functional cases with a security oracle.
- Recording that a security control is missing rather than inventing one.

---

## Canonical Output Format

Security test documents use a **hybrid + table-oriented format**:

- suite-level context remains section-based;
- the complete executable security inventory **MUST be represented by one canonical Markdown table** under `## Security Tests`;
- each executable security test **MUST occupy one row** in that canonical table;
- shared setup, authorization notes, execution notes, open questions, and coverage summary remain sections when appropriate.

The canonical security inventory **MUST NOT** be rendered as section-per-test content such as `### SEC-001`.

---

## File Name

The canonical security artifact is named `Security-Tests.md`.

When more than one security file is kept for the same source, each file carries a version suffix starting at `v1.0`: `Security-Tests-v1.0.md`.

---

## Template Structure

```text
# Security Tests

## Security Test Suite Summary

## Security Source / Authority

## Shared Preconditions / Environment

## Security Tests
    → one canonical security table containing all executable SEC-* rows

## Shared Test Data / Dependencies

## Execution Notes

## Open Questions

## Coverage Summary
```

---

## Canonical Security Test Table

| SEC Test ID | Control / Objective | Surface | Actor / Role | Preconditions / Setup | Test Steps | Test Data | Expected Result | Priority | Traceability |
|---|---|---|---|---|---|---|---|---|---|
| SEC-001 | <stated security control> | UI / API / Session / Data / Config | <stated actor or role> | <setup> | 1. <step><br>2. <step> | <logical data> | <observable secure outcome> | High / Medium / Low | <REQ / policy / TC / API IDs> |

### Mandatory Representation Rules

1. `## Security Tests` **MUST contain one canonical Markdown table for the executable security inventory**.
2. Every executable `SEC-*` **MUST appear as a row in that table**.
3. Do **not** create `### SEC-*` or equivalent section-per-test representations in canonical output.
4. Do **not** create a separate steps table for each security test.
5. Ordered steps **MUST be written inside the `Test Steps` cell** using numbered text separated by `<br>`.
6. The `Expected Result` cell **MUST contain the authoritative secure outcome**.
7. Test steps **MUST** describe verification. They **MUST NOT** include exploit code, attack payloads, credential-attack procedures, or unauthorized scanning instructions.
8. Clarification-dependent controls without an authoritative oracle **MUST NOT be promoted into executable `SEC-*` rows**.

### Column Rules

| Column | Requirement |
|---|---|
| SEC Test ID | Stable unique identifier, e.g. `SEC-001`. |
| Control / Objective | Stated security control under verification. |
| Surface | UI, API, Session, Data, Config, or another source-stated surface. |
| Actor / Role | Stated actor or role. Leave explicit when unknown. |
| Preconditions / Setup | Required account, environment, authorization, and data. |
| Test Steps | Ordered executable verification steps. Use `<br>` between numbered steps inside the Markdown table cell. |
| Test Data | Logical data needed for the check. Do not include live secrets. |
| Expected Result | Observable secure outcome grounded in the authoritative source. |
| Priority | Execution/design priority preserved from risk or project context. |
| Traceability | Requirement, policy, rule, or supporting case references that justify the case. |

---

## Writing Guidelines

- Do not invent authentication schemes, roles, encryption, or headers.
- Do not treat a hidden UI control as proof of authorization unless the source states that enforcement.
- Keep missing roles, controls, and authorized scope as open questions.
- Do not include live credentials or secrets in test data.

---

## Expected Output

A completed security-test artifact should:

- list every executable security case in one canonical table;
- keep invented controls and exploit procedures out of the suite;
- trace each case to a stated control;
- support authorized execution without regenerating the functional suite.

---

## Validation

Before delivery, verify that:

- every executable `SEC-*` appears exactly once;
- no control or role is fabricated;
- no exploit procedure appears in steps or data;
- the defined-case count equals unique `SEC-*` rows;
- clarification-dependent controls remain open questions.

---

## Related Templates

- `TestCase.md`
- `E2E-Test.md`
