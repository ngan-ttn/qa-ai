# Acceptance Evidence

## Purpose

This template provides a structured approach for packaging image and video evidence of executed test cases for project acceptance.

Its purpose is to show **which defined cases were executed and which evidence files prove that execution**, without rewriting the testcase suite.

---

## Canonical Output Format

Acceptance-evidence artifacts use a **hybrid format**. Acceptance context, scenario grouping, gaps, assumptions, and execution notes remain section-based. The canonical evidence inventory is maintained as one table with one row per defined executable test case.

Evidence rows MUST reuse existing `TC-*`, `E2E-*`, `UI-*`, or `API-*` IDs. They MUST NOT create a second executable inventory with new expected results.

Execution MAY be grouped by scenario. Completeness MUST still be counted at defined test-case ID level.

---

## File Name

The canonical acceptance-evidence artifact is named `Acceptance-Evidence.md`.

When more than one acceptance pack is kept for the same source, each file carries the execution date as `mm-dd-yyyy`: `Acceptance-Evidence-12-23-2026.md`.

---

## Template Structure

```text
# Acceptance Evidence

## Evidence Summary

## Acceptance Context

## Defined Inventory

## Scenario Grouping

## Evidence Inventory
    → canonical evidence table; one row per defined test case

## Completeness Gaps

## Assumptions / Open Questions

## Execution Notes
```

---

## Canonical Evidence Table

| Evidence ID | Test Case ID | Scenario ID | Execution Date | Status | Evidence Type | Evidence Path | Capture Scope | Completeness |
|---|---|---|---|---|---|---|---|---|
| EVD-001 | TC-001 | SC-001 | 12/23/2026 | PASS | video | evidence/12-23-2026/SC-001.mp4 | Scenario | Complete |

### Column Rules

| Column | Requirement |
|---|---|
| Evidence ID | Stable unique identifier, e.g. `EVD-001`. |
| Test Case ID | Existing executable ID, such as `TC-001` or `E2E-001`. The ID MUST exist in the supplied artifact. |
| Scenario ID | Scenario that owns the case, when the source inventory records one. Leave empty only when the source has no scenario ID. |
| Execution Date | `mm/dd/yyyy` date of the current execution, or empty when the case is not executed. |
| Status | Current execution status of the case: `PASS`, `FAIL`, `NOT RUN`, `PENDING`, or the Phase 18 equivalent already recorded for that run. |
| Evidence Type | `screenshot`, `video`, or `both`. Empty when no evidence file exists. A case does not need both screenshot and video unless the project explicitly requires both. Use `screenshot` when a still can show the asserted result. Use `video` when a still cannot show the asserted behavior clearly, such as navigation from one screen to another, searching a value, loading, reload, or rapid/timed interaction. |
| Evidence Path | Relative path of the captured image or video that matches Evidence Type. Empty when evidence is missing. |
| Capture Scope | `Test Case` when the file was captured for this case alone; `Scenario` when one file covers several listed cases of the same scenario. |
| Completeness | `Complete`, `Missing Execution`, `Missing Evidence`, or `Blocked`. |

---

## Writing Guidelines

- Include every defined executable case. Do not drop a case because execution was grouped by scenario.
- Reuse the current testcase suite. Do not renumber or rewrite `TC-*` rows for evidence.
- A scenario capture may be shared by several cases, but each case still occupies its own row.
- Record `Missing Execution` when a defined case has no current result.
- Record `Missing Evidence` when a case was executed and the required image or video is absent.
- Do not require both a screenshot and a video for every case. Choose `screenshot` or `video` from what the case must prove. Use video when a still image cannot show the asserted behavior clearly.
- Do not invent evidence files, paths, or capture results.
- Do not treat smoke scope, a scenario sample, or a failed-case subset as full acceptance coverage.
- Keep the current testcase suite as the source of expected results.

---

## Expected Output

A completed acceptance-evidence artifact should:

- list every defined executable case;
- show the current execution status of each case;
- point to the image or video that supports each executed case;
- allow scenario-grouped capture without hiding missing cases;
- make missing execution and missing evidence explicit;
- support stakeholder review without regenerating the testcase suite.

---

## Validation

Before delivery, verify that:

- every defined Test Case ID appears exactly once;
- every Test Case ID exists in the supplied artifacts;
- no selected ID is fabricated;
- every `Complete` row has an evidence path that exists;
- scenario-scoped evidence still lists every covered case;
- the defined-case count equals the number of unique Test Case IDs in the evidence table;
- `Complete + Missing Execution + Missing Evidence + Blocked` equals the defined-case count.

A count mismatch, a missing defined case, or a `Complete` row without an existing evidence file is a validation failure and must be corrected before delivery.

---

## Related Templates

- `TestCase.md`
- `E2E-Test.md`
- `UI-Test.md`
- `Smoke-Test.md`
