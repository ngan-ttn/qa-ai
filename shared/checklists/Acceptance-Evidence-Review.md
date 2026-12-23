# Acceptance Evidence Review Checklist

## Purpose

The `Acceptance-Evidence-Review` checklist defines the validation criteria for assessing an acceptance-evidence pack of executed test cases.

Its purpose is to ensure that evidence is tied to defined cases, scenario grouping does not drop cases, and completeness counts are internally consistent.

This checklist defines **what should be validated**. It does not define **how tests are executed or how evidence is captured**.

---

## Scope

This checklist applies to structured acceptance-evidence artifacts produced by QA engineers or AI capabilities.

---

## How To Use

Apply this checklist after the acceptance-evidence artifact has been completed.

- Verify all **MUST** criteria.
- Evaluate **SHOULD** criteria where applicable.
- Record review findings.
- Determine the final review result.

---

## Validation Categories

### 1. Completeness

| Validation Criteria | Level |
|---|:---:|
| Acceptance cycle and defined inventory are identified. | MUST |
| Every defined executable case appears exactly once. | MUST |
| Missing execution and missing evidence are explicit. | MUST |
| Completeness is counted at defined test-case ID level. | MUST |

### 2. Reuse of the Current Suite

| Validation Criteria | Level |
|---|:---:|
| Evidence rows reuse existing `TC-*`, `E2E-*`, `UI-*`, or `API-*` IDs. | MUST |
| The current testcase suite is not rewritten or duplicated with new expected results. | MUST |
| Every Test Case ID exists in the supplied artifacts. | MUST |
| Smoke scope or a scenario sample is not treated as the full defined suite. | MUST |

### 3. Scenario Grouping and Evidence

| Validation Criteria | Level |
|---|:---:|
| Scenario-grouped execution still lists every covered case. | MUST |
| A shared scenario file is referenced only by cases that scenario executed. | MUST |
| Every `Complete` row has an existing image or video path. | MUST |
| A case is not required to have both a screenshot and a video unless the project explicitly requires both. | MUST |
| Video is used when a still image cannot show the asserted behavior clearly, such as navigation, search, loading, reload, or rapid/timed interaction. | MUST |
| Evidence files, paths, or capture results are not fabricated. | MUST |
| Capture Scope is `Test Case` or `Scenario`. | MUST |
| Evidence Type is `screenshot`, `video`, or `both`, and Evidence Path matches that type. | MUST |

### 4. Traceability and Counts

| Validation Criteria | Level |
|---|:---:|
| Execution Date and Status come from the recorded run. | MUST |
| The defined-case count equals unique Test Case IDs in the evidence table. | MUST |
| Completeness totals reconcile with the defined-case count. | MUST |
| No selected ID is fabricated. | MUST |

---

## Acceptance Criteria

| Review Result | Criteria |
|---|---|
| **PASS** | All **MUST** criteria are satisfied. Every defined case is listed, and complete rows have existing evidence. |
| **FAIL** | One or more **MUST** criteria are not satisfied, including missing defined cases, fabricated IDs or files, or count mismatches. |

---

## Common Review Findings

| Category | Typical Findings |
|---|---|
| Completeness | Scenario rows replace case rows, so some defined cases disappear |
| Evidence | A `Complete` row points to a missing file |
| Reuse | New cases written instead of referencing current `TC-*` IDs |
| Scope | Smoke subset or one happy-path scenario presented as full acceptance evidence |
| Counts | Reported complete count does not match unique Complete IDs |

---

## References

- `shared/templates/Acceptance-Evidence.md`
- `skills/acceptance-evidence/README.md`
- `workflows/acceptance-evidence-packaging/README.md`
- `shared/standards/Execution.md`
