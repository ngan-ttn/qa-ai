# Design Baseline

## Purpose

This template records the QC-approved design baseline used by UI regression execution.

The Design Inventory remains the design specification. This baseline freezes the approved inventory identity, frame, viewport, and evidence references. AI may prepare a baseline in `Review`. Only QC may mark it `Approved`.

---

## When to Use

Use this template when:

- Initial Design Setup has produced a validated Design Inventory and UI suite;
- QC is asked to approve a design baseline;
- Regression Execution must load an approved oracle snapshot.

---

## Canonical Output Format

The baseline is section-based, with one baseline-input table.

Do not store secrets. Do not copy expected values from the running application.

---

## File Name

The canonical baseline is named `Design-Baseline.md`.

---

## Template Structure

```text
# Design Baseline

## Baseline Summary

## Approval

## Source Authority

## Baseline Inputs

## Evidence

## Open Questions
```

---

## Baseline Inputs Table

| Field | Value | Classification | Traceability |
|---|---|---|---|
| Baseline ID | <BL-001> | Confirmed | setup run |
| Approval Status | Draft / Review / Approved / Superseded | Confirmed | QC approval record |
| Design Inventory Path | <path to Design-Inventory.md> | Confirmed | Design Inventory |
| Design Inventory Checksum | <sha256 or Unknown> | Confirmed / Unknown | Design Inventory file |
| UI Suite Path | <path to UI-Tests.md> | Confirmed | approved UI-* suite |
| Frame Scope | <frame or screen> | Confirmed | UI Project Profile |
| Screen ID | <screen id> | Confirmed | UI Project Profile |
| Viewport | <width x height> | Confirmed | Figma frame or profile |
| Baseline Screenshot | <evidence path or Unknown> | Confirmed / Unknown | captured design or approved UI evidence |

### Rules

1. `Approval Status` MUST be `Draft`, `Review`, `Approved`, or `Superseded`.
2. AI generation MUST leave `Approval Status` as `Review` unless QC explicitly approved the baseline.
3. Regression Execution MUST stop at `Blocked` unless `Approval Status` is `Approved`.
4. Design Inventory is the design specification. Do not create a second specification format.
5. Baseline Screenshot is evidence. It is not a replacement oracle for unread Inspect values.

---

## Approval

Record who approved the baseline and when. If approval is missing, keep `Review` and stop regression at the approval gate.

---

## Related Templates

- `Design-Inventory.md`
- `UI-Test.md`
- `UI-Project-Profile.md`
- `UI-Verification-Report.md`
