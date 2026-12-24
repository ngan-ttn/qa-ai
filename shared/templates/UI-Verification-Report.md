# UI Verification Report

## Purpose

This template records the result of executing a running UI against an authoritative design oracle.

Its purpose is to show **what was checked, what the design required, what the UI showed, and which evidence supports the result**.

---

## When to Use

Use this template when:

- Verifying a website against Figma Inspect or a Design Inventory produced from that Inspect readout.
- Executing an existing `UI-*` inventory against a running UI.
- Recording Pass / Fail / Blocked results with screenshots, measurements, or visual-diff evidence.
- Recording regression execution against an approved design baseline.
- Keeping requirement/design gaps visible during UI verification.

---

## Canonical Output Format

UI verification reports use a **hybrid + table-oriented format**:

- environment, oracle, and gap notes remain section-based;
- the complete verification inventory **MUST be represented by one canonical Markdown table** under `## Verification Results`;
- each in-scope check **MUST occupy one row** in that canonical table.

The canonical verification inventory **MUST NOT** be rendered as section-per-check content such as `### UI-001` or `### UV-001`.

---

## File Name

The canonical UI verification artifact is named `UI-Verification-Report.md`.

When more than one report is kept, include the frame, build, or date in the file name, for example `UI-Verification-Report-Cart-Desktop-Default-12-24-2026.md`.

---

## Template Structure

```text
# UI Verification Report

## Verification Summary

## Oracle / Authority

## Baseline

## Environment

## Scope

## Verification Results
    → one canonical verification table containing all in-scope Check ID rows

## Console / Network

## Defect Candidates

## Requirement / Design Gaps

## Open Questions

## Evidence Notes
```

---

## Canonical Verification Results Table

| Check ID | Screen / Frame | Element / Component | Check Type | Viewport / State | Oracle | Observed | Status | Evidence | Traceability |
|---|---|---|---|---|---|---|---|---|---|
| UI-001 | <frame> | <element> | Typography | <viewport and state> | <design value> | <measured value> | Pass / Fail / Blocked | <evidence path or Blocked note> | <DF-* / UI-* / Figma / REQ> |
| UV-001 | <frame> | <element> | Color | <viewport and state> | <design value> | <measured value or Blocked reason> | Pass / Fail / Blocked | <evidence path or Blocked note> | <DF-* / Figma> |

### Mandatory Representation Rules

1. `## Verification Results` **MUST contain one canonical Markdown table for the verification inventory**.
2. Every in-scope check **MUST appear as a row in that table**.
3. Do **not** create `### UI-*`, `### UV-*`, or equivalent section-per-check representations.
4. `Check ID` **MUST** reuse `UI-*` when a UI inventory is in scope. Otherwise use `UV-*`.
5. `Status` **MUST** be `Pass`, `Fail`, or `Blocked`.
6. `Oracle` **MUST** come from Figma Inspect, a Design Inventory produced from that Inspect readout, an existing `UI-*` expected result, or the owning requirement. It **MUST NOT** come from the running application. When Figma is absent, another supplied design source may be the oracle.
7. `Pass` and `Fail` rows **MUST** include an evidence path.
8. `Blocked` rows **MUST** record the blocker in `Observed` or `Evidence`.
9. Visual-diff output **MUST NOT** be treated as an automatic Fail unless the project supplied a tolerance.
10. Additional summary tables may supplement the artifact, but **MUST NOT duplicate the verification inventory**.

### Column Rules

| Column | Requirement |
|---|---|
| Check ID | Existing `UI-*` ID, or stable `UV-*` ID when no UI inventory is in scope. |
| Screen / Frame | Design frame or screen under verification. |
| Element / Component | Control, text, container, or component being checked. |
| Check Type | One primary check type: Typography, Color, Spacing, Layout, Copy, State, Navigation, Responsive, or Visibility. |
| Viewport / State | Viewport and designed state used for the check. |
| Oracle | Authoritative expected value. |
| Observed | Measured or visible result, or the Blocked reason. |
| Status | `Pass`, `Fail`, or `Blocked`. |
| Evidence | Screenshot, CSS dump, visual-diff file, or Blocked note. |
| Traceability | Design fact, UI test, Figma frame, or requirement references. |

### Status Guidance

| Status | Use when |
|---|---|
| Pass | The UI was opened and the observed result matches the oracle. |
| Fail | The UI was opened and measured, and the observed result does not match the oracle. |
| Blocked | The environment, oracle, designed state, or measurement method prevented a reliable result. |

---

## Section Descriptions

| Section | Description |
|---|---|
| Verification Summary | Counts of Pass, Fail, and Blocked checks. Counts must reconcile with unique Check IDs. |
| Oracle / Authority | Figma URL, Inspect access, Design Inventory, UI inventory, and requirement sources used. |
| Baseline | Approved `Design-Baseline.md` identity and approval status when regression execution is in scope. |
| Environment | Website URL, build, browser, viewport, and account context. Do not record secrets. |
| Scope | Frames, states, and checks in scope. |
| Verification Results | Maintain the **single canonical verification inventory** in table form. |
| Console / Network | Console and network errors collected during execution. Supporting evidence only. |
| Defect Candidates | Observed mismatches that may later be logged. Proposals require evidence and QC approval. Do not file tickets from this section alone. When QC asks to log several approved UI defects from the same screen in one run, they share one ticket and the `UI Defects` table. |
| Requirement / Design Gaps | Every conflict between requirement and design when both sources exist. |
| Open Questions | Unknown design values and unmeasured properties. |
| Evidence Notes | Capture method and file locations. Do not invent files. |

---

## Writing Guidelines

When creating a UI verification report:

- Keep Figma Inspect, or the Design Inventory produced from that Inspect readout, as the visual oracle.
- Inspect the running UI for observed DOM/CSS/state values.
- Keep the running application as observed behavior only.
- If Figma exists but Inspect cannot be read, mark affected checks `Blocked`.
- Reuse `UI-*` IDs when executing an existing UI inventory.
- Use `UV-*` only when verifying confirmed design facts without generating UI tests.
- Compare confirmed values exactly unless the project supplied a tolerance.
- Use visual diff as supporting evidence.
- Do not change oracle values to make a check pass.
- Record console and network errors without treating them as design oracles.
- Draft defect proposals only for Fail rows that have evidence.
- Require QC approval before treating a proposal as an accepted defect.
- Do not fabricate evidence.
- Do not log defects unless asked.
- When QC asks to log several approved UI defects from the same screen in one run, file one ticket and use the `UI Defects` table.

---

## Expected Output

A completed UI verification report should:

- Identify the oracle, environment, and scope.
- Record one result row per in-scope check.
- Separate Pass, Fail, and Blocked.
- Point to real evidence for Pass and Fail rows.
- Keep unknown oracle values out of Pass/Fail assertions.
- Contain exactly one canonical verification inventory representation.

---

## Validation

Before delivery, verify that:

- `## Verification Results` contains the canonical Markdown table;
- every Check ID appears exactly once;
- Status values are only `Pass`, `Fail`, or `Blocked`;
- Oracle values are source-grounded;
- Pass and Fail rows have evidence paths;
- Blocked rows record a blocker;
- reported status counts reconcile with unique Check IDs;
- supporting tables do not duplicate the canonical verification inventory.

If any mandatory representation rule fails, the artifact is **not canonical-format compliant** and must be corrected before delivery.

---

## Related Templates

- `UI-Project-Profile.md`
- `Design-Inventory.md`
- `Design-Baseline.md`
- `UI-Test.md`
- `Acceptance-Evidence.md`
