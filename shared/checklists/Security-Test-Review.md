# Security Test Review Checklist

## Purpose

The `Security-Test-Review` checklist defines the validation criteria for assessing structured security-test artifacts produced from authoritative security controls.

Its purpose is to ensure that security tests are source-grounded, executable, traceable, and free of invented controls or exploit procedures.

This checklist defines **what should be validated**. It does not define **how security tests are created or executed**.

---

## Scope

This checklist applies to structured security-test artifacts produced by QA engineers or AI capabilities.

---

## How To Use

Apply this checklist after the security-test artifact has been completed.

- Verify all **MUST** criteria.
- Evaluate **SHOULD** criteria where applicable.
- Record review findings.
- Determine the final review result.

---

## Validation Categories

### 1. Canonical Format

| Validation Criteria | Level |
|---|:---:|
| `## Security Tests` contains exactly one canonical inventory table. | MUST |
| Every executable `SEC-*` appears exactly once as a table row. | MUST |
| The table uses the 10 canonical columns in the required order. | MUST |
| No `### SEC-*` or section-per-test rendering is used. | MUST |

### 2. Source Grounding and Safety

| Validation Criteria | Level |
|---|:---:|
| Each executable security test traces to a stated control, role, or policy. | MUST |
| Roles, authentication schemes, and controls are not invented. | MUST |
| A missing control remains an open question rather than an executable row. | MUST |
| Steps describe verification and do not include exploit payloads, credential-attack procedures, or unauthorized scanning instructions. | MUST |
| Live secrets are not written into test data. | MUST |

### 3. Coverage and Executability

| Validation Criteria | Level |
|---|:---:|
| In-scope security controls are identified or an explicit gap is recorded. | MUST |
| Each case has one primary security objective. | MUST |
| Steps are executable by a qualified tester within authorized scope. | MUST |
| Expected results are observable secure outcomes. | MUST |
| UI hiding is not treated as authorization unless the source states that enforcement. | MUST |

### 4. Traceability and Counts

| Validation Criteria | Level |
|---|:---:|
| Traceability cites the requirement, policy, or supporting case that justifies the check. | MUST |
| Reported security counts reconcile with actual unique `SEC-*` rows. | MUST |

---

## Acceptance Criteria

| Review Result | Criteria |
|---|---|
| **PASS** | All **MUST** criteria are satisfied. No critical review findings remain unresolved. |
| **FAIL** | One or more **MUST** criteria are not satisfied, including invented controls, exploit procedures, or missing defined controls. |

---

## Common Review Findings

| Category | Typical Findings |
|---|---|
| Source Grounding | An admin role added without a source statement |
| Safety | A case includes an exploit payload instead of a verification step |
| Coverage | A stated authorization rule left only as a happy-path `TC-*` case |
| Format | Section-per-test rendering instead of one `SEC-*` table |

---

## References

- `skills/security-test-generator/README.md`
- `shared/templates/Security-Test.md`
- `shared/knowledge/api/Security-Testing.md`
