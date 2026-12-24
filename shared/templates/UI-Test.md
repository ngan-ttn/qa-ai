# UI Test

## Purpose

This template provides a structured approach for creating executable UI tests from Figma Inspect, design specifications, mockups, and other authoritative UI sources.

Its purpose is to define **how visible interface behavior and visual properties should be verified**, including cases where design exists before a detailed requirement.

---

## When to Use

Use this template when:

- Writing UI tests from Figma Inspect frames, components, or design tokens.
- Checking visual properties such as font size, color, spacing, radius, or layout.
- Covering designed screens, states, copy, and responsive variants.
- Expanding generic functional cases with design-specific UI assertions.
- Recording UI coverage when a design source is the available oracle.

---

## Canonical Output Format

UI test documents use a **hybrid + table-oriented format**:

- suite-level context remains section-based;
- the complete executable UI test inventory **MUST be represented by one canonical Markdown table** under `## UI Tests`;
- each executable UI test **MUST occupy one row** in that canonical table;
- shared setup, design-source notes, execution notes, open questions, and coverage summary remain sections when appropriate.

The canonical UI test inventory **MUST NOT** be rendered as section-per-test content such as `### UI-001`. A document is not compliant merely because each UI test section contains its own table.

---

## Template Structure

```text
# UI Tests

## UI Test Suite Summary

## Design Source / Authority

## Shared Preconditions / Environment

## UI Tests
    → one canonical UI test table containing all executable UI-* rows

## Shared Test Data / Dependencies

## Execution Notes

## Open Questions

## Coverage Summary
```

---

## Canonical UI Test Table

| UI Test ID | Screen / Frame | Element / Component | Check Type | Viewport / State | Preconditions / Setup | Test Steps | Expected Result | Priority | Traceability |
|---|---|---|---|---|---|---|---|---|---|
| UI-001 | <frame or screen> | <element> | Typography / Color / Spacing / Layout / Copy / State / Navigation / Responsive / Visibility | <viewport and designed state> | <setup> | 1. <step><br>2. <step> | <observable UI result, including exact design values when confirmed> | High / Medium / Low | <Figma frame / token / REQ / AC IDs> |
| UI-002 | <frame or screen> | <element> | Copy | <viewport and designed state> | <setup> | 1. <step><br>2. <step> | <visible text or state from the design> | High / Medium / Low | <Figma frame / token / REQ / AC IDs> |

### Mandatory Representation Rules

1. `## UI Tests` **MUST contain one canonical Markdown table for the executable UI test inventory**.
2. Every executable `UI-*` **MUST appear as a row in that table**.
3. Do **not** create `### UI-*` or equivalent section-per-test representations in canonical output.
4. Do **not** create a separate steps table for each UI test.
5. Ordered steps **MUST be written inside the `Test Steps` cell** using numbered text separated by `<br>`.
6. The `Expected Result` cell **MUST contain the authoritative observable UI outcome**. Visual values such as font size or color **MUST** be the values stated by the design source when those checks are in scope.
7. Shared preconditions may be defined once in supporting sections and referenced from rows, but case-specific setup **MUST remain visible in the applicable row**.
8. Clarification-dependent items without an authoritative visual oracle **MUST NOT be promoted into executable `UI-*` rows**.
9. Additional summary or traceability tables may supplement the artifact, but **MUST NOT duplicate the UI test inventory in another representation**.

### Column Rules

| Column | Requirement |
|---|---|
| UI Test ID | Stable unique identifier, e.g. `UI-001`. |
| Screen / Frame | Design frame, screen, or equivalent UI surface under test. |
| Element / Component | Control, text, container, or component being checked. |
| Check Type | One primary check type: Typography, Color, Spacing, Layout, Copy, State, Navigation, Responsive, or Visibility. |
| Viewport / State | Designed viewport and UI state, such as desktop default or mobile error. |
| Preconditions / Setup | Required screen, data, viewport, and design-source access. |
| Test Steps | Ordered executable steps. Use `<br>` between numbered steps inside the Markdown table cell. |
| Expected Result | Observable UI outcome grounded in Figma/design or another authoritative source. |
| Priority | Execution/design priority preserved from risk or project context. |
| Traceability | Figma frame, component, token, requirement, or acceptance-criterion references that justify the case. |

### Check Type Guidance

| Check Type | Use when verifying |
|---|---|
| Typography | Font family, size, weight, line height, or text style stated by the design. |
| Color | Text, background, border, success, error, or other stated color values. |
| Spacing | Padding, gap, margin, radius, or stated size. |
| Layout | Order, alignment, containment, or overflow against the designed layout. |
| Copy | Visible labels, placeholders, messages, or helper text. |
| State | Designed default, success, error, empty, disabled, or other shown state. |
| Navigation | Designed destination or navigation change. |
| Responsive | Layout or visibility at a designed viewport or breakpoint. |
| Visibility | Presence or absence of a designed element. |

Use one primary check type per row whenever practical. Do not combine unrelated visual properties into one row merely to reduce count.

---

## Section Descriptions

| Section | Description |
|---|---|
| UI Test Suite Summary | Overview of the screens, flows, and visual scope covered. |
| Design Source / Authority | Identify Figma/design/requirement sources and list every gap between them. |
| Shared Preconditions / Environment | Setup that applies to many UI tests, including viewport and design access. |
| UI Tests | Maintain the **single canonical executable UI test inventory** in table form. |
| Shared Test Data / Dependencies | Reusable accounts, viewports, browsers, or design access needed by multiple cases. |
| Execution Notes | Measurement or inspection notes that the source supports. Do not invent a tool. |
| Open Questions | Unstated visual values, undesigned states, or source conflicts. |
| Coverage Summary | Summarize frame/state/token coverage and known gaps. |

---

## Writing Guidelines

When creating UI tests:

- Verify one logical UI objective per test whenever practical.
- Trace every executable row to a Figma Inspect node, design token, Design Inventory fact, or other authoritative UI source.
- Use exact design values for font size, color, spacing, and similar properties when those values are confirmed.
- Keep basic flow tests at the design's visible abstraction level when no detailed requirement exists.
- Do not invent visual tokens from screenshots, generic UI kits, or implementation guesses.
- Do not invent a default visual tolerance.
- Keep undesigned states and unstated values in Open Questions.
- Use `<br>` for multiple ordered steps in a table cell.

---

## Expected Output

A completed UI test document should:

- Provide executable UI verification procedures.
- Cover designed screens, states, and in-scope visual properties that have an authoritative oracle.
- Make Figma/design traceability easy to scan.
- Support repeatable manual or automated execution.
- Contain exactly one canonical UI test inventory representation.

---

## Validation

Before delivery, verify that:

- `## UI Tests` contains the canonical Markdown table;
- every executable `UI-*` appears exactly once in the canonical inventory;
- no `### UI-*` or equivalent section-per-test representation exists;
- numbered steps use `<br>` inside the `Test Steps` cell;
- each expected result is observable and source-grounded;
- visual values are not invented;
- clarification-dependent UI checks without an authoritative oracle are excluded from executable rows;
- supporting tables do not duplicate the canonical UI test inventory.

If any mandatory representation rule fails, the artifact is **not canonical-format compliant** and must be corrected before delivery.

---

## Related Templates

- `TestCase.md`
- `Scenario.md`
- `Requirement-Analysis.md`
