# Smoke Test Review Checklist

## Purpose

The `Smoke-Test-Review` checklist defines the validation criteria for assessing a smoke subset selected from an existing test inventory.

Its purpose is to ensure that smoke scope is critical-function based, reuses current tests, traceable, and internally consistent.

This checklist defines **what should be validated**. It does not define **how smoke selection is performed**.

---

## Scope

This checklist applies to structured smoke-scope artifacts produced by QA engineers or AI capabilities.

---

## How To Use

Apply this checklist after the smoke artifact has been completed.

- Verify all **MUST** criteria.
- Evaluate **SHOULD** criteria where applicable.
- Record review findings.
- Determine the final review result.

---

## Validation Categories

### 1. Completeness

| Validation Criteria | Level |
|---|:---:|
| Build or release context is identified. | MUST |
| Critical functions are identified from an authoritative source, or the missing source is explicit. | MUST |
| Existing coverage used as the selection pool is identified. | MUST |
| Coverage gaps for confirmed critical functions are explicit. | MUST |

### 2. Reuse of the Current Suite

| Validation Criteria | Level |
|---|:---:|
| Smoke scope reuses existing `TC-*`, `E2E-*`, `UI-*`, or `API-*` IDs. | MUST |
| The current testcase suite is not rewritten or duplicated with new expected results. | MUST |
| Every selected Source Test ID exists in the supplied artifacts. | MUST |
| Atomic or journey cases are not copied into a second executable inventory. | SHOULD |

### 3. Selection Quality

| Validation Criteria | Level |
|---|:---:|
| Every Include row traces to a stated critical function. | MUST |
| Depth or display cases are not promoted to smoke without rationale. | SHOULD |
| Scope is not selected by percentage or target count. | MUST |
| Regression Minimum is not treated as smoke unless the project equates them. | MUST |
| The full suite is not labeled smoke merely because a release occurred. | MUST |
| Clarification-dependent behavior without an oracle is not executable smoke content. | MUST |

### 4. Traceability and Counts

| Validation Criteria | Level |
|---|:---:|
| Traceability cites the requirement, release, or smoke-policy source. | MUST |
| The reported smoke count equals the unique Include Source Test IDs. | MUST |
| No selected ID is fabricated. | MUST |

---

## Acceptance Criteria

| Review Result | Criteria |
|---|---|
| **PASS** | All **MUST** criteria are satisfied. Smoke scope reuses existing IDs and is evidence-based. |
| **FAIL** | One or more **MUST** criteria are not satisfied, including fabricated IDs, rewritten expected results, or count mismatches. |

---

## Common Review Findings

| Category | Typical Findings |
|---|---|
| Reuse | New smoke cases written instead of referencing current `TC-*` IDs |
| Selection | Full suite or Regression Minimum labeled as smoke without project evidence |
| Traceability | Selected ID does not exist in the current suite |
| Counts | Reported smoke count does not match unique Include IDs |
| Gaps | Critical function has no case, and a new expected result was invented |

---

## References

- `shared/templates/Smoke-Test.md`
- `skills/smoke-test/README.md`
- `workflows/smoke-test-selection/README.md`
- `shared/glossary/QA-Terms.md`
