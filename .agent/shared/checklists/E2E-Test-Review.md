# E2E Test Review Checklist

## Purpose

The `E2E-Test-Review` checklist defines the validation criteria for assessing the quality of structured end-to-end test artifacts produced from authoritative actor journeys.

Its purpose is to ensure that e2e tests are complete, source-grounded, executable, traceable, and compliant with the canonical e2e representation.

This checklist defines **what should be validated**. It does not define **how e2e tests are created**.

---

## Scope

This checklist applies to structured e2e test artifacts produced by QA engineers or AI capabilities.

Artifacts reviewed by this checklist include:

- Canonical e2e test inventory format
- Journey-source authority
- Actor, goal, and path coverage
- Main, alternate, and exception journeys
- Expected journey outcomes
- Traceability to requirements and supporting atomic cases
- Open questions and source conflicts

---

## How To Use

Apply this checklist after the e2e test artifact has been completed.

- Verify all **MUST** criteria.
- Evaluate **SHOULD** criteria where applicable.
- Record review findings.
- Determine the final review result.

---

## Validation Categories

### 1. Canonical Format

| Validation Criteria | Level |
|---------------------|:-----:|
| `## E2E Tests` contains exactly one canonical inventory table. | MUST |
| Every executable `E2E-*` appears exactly once as a table row. | MUST |
| The table uses the 10 canonical columns in the required order. | MUST |
| No `### E2E-*` or section-per-test rendering is used. | MUST |
| Ordered steps use numbered text and `<br>` inside the `Test Steps` cell. | MUST |

---

### 2. Source Grounding

| Validation Criteria | Level |
|---------------------|:-----:|
| Each executable e2e test traces to an authoritative actor goal and stated steps. | MUST |
| Journeys, systems, integrations, roles, and postconditions are not invented. | MUST |
| An isolated rule is not promoted to an e2e journey without a stated multi-step goal. | MUST |
| Expected results stay at the source's abstraction level when observability is not defined. | MUST |
| When both a requirement and Figma/design are supplied, the review lists every journey gap between them. | MUST |
| Requirement/design conflicts are recorded rather than silently resolved. | MUST |

---

### 3. Coverage

| Validation Criteria | Level |
|---------------------|:-----:|
| In-scope actor journeys are identified or an explicit gap is recorded. | MUST |
| Stated main success paths that are in scope have e2e coverage or an explicit gap. | MUST |
| Stated alternate and exception paths are covered when the source places them in scope. | SHOULD |
| Journeys that cannot be established from the source remain open questions rather than executable rows. | MUST |
| Atomic `TC-*` coverage is referenced where it supports a journey step. | SHOULD |

---

### 4. Executability

| Validation Criteria | Level |
|---------------------|:-----:|
| Each e2e test has one primary journey objective. | MUST |
| Steps are ordered and executable by a qualified tester. | MUST |
| Expected results are observable journey outcomes. | MUST |
| Unstated tools, APIs, selectors, or stores are not invented as the observation method. | SHOULD |
| Clarification-dependent journeys without an oracle stay outside executable rows. | MUST |

---

### 5. Traceability and Counts

| Validation Criteria | Level |
|---------------------|:-----:|
| Traceability cites the requirement, rule, scenario, or supporting case that justifies the journey. | MUST |
| Reported e2e counts reconcile with actual unique `E2E-*` rows. | MUST |
| Atomic functional cases are not duplicated unless the e2e test adds journey-level value. | SHOULD |

---

## Acceptance Criteria

| Review Result | Criteria |
|---------------|----------|
| **PASS** | All **MUST** criteria are satisfied. No critical review findings remain unresolved. |
| **FAIL** | One or more **MUST** criteria are not satisfied, or critical findings prevent reliable journey verification. |

---

## Common Review Findings

| Category | Typical Findings |
|----------|------------------|
| Source Grounding | Checkout or payment journey added without a source statement |
| Coverage | Main actor goal left only as isolated `TC-*` cases |
| Executability | Journey expected result invents a database or API assertion |
| Conflict Handling | Figma and requirement disagree on a journey destination and the artifact silently picks one |
| Format | Section-per-test rendering instead of one `E2E-*` table |

---

## References

- `skills/e2e-test-generator/README.md`
- `shared/templates/E2E-Test.md`
- `shared/standards/`
- `shared/knowledge/testing-techniques/Specification-Based/Use-Case-Testing.md`
