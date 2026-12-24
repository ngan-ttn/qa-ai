# Design Inventory

## Purpose

This template records authoritative UI facts read from Figma Inspect or another design source.

Its purpose is to preserve **what the design actually shows** before UI tests are written or a running UI is verified. The Design Inventory is the canonical design specification. Do not create a second specification format.

---

## When to Use

Use this template when:

- Inspecting Figma frames, components, or design tokens through Inspect.
- Recording node identity from a readable Figma Inspect session.
- Recording frame size, hierarchy, layout, typography, color, spacing, state, or design constraints.
- Supplying a reusable design oracle to UI test design or UI verification.
- Keeping unread visual values explicit.

---

## Canonical Output Format

Design-inventory documents use a **hybrid + table-oriented format**:

- suite-level context remains section-based;
- the complete design-fact inventory **MUST be represented by one canonical Markdown table** under `## Design Facts`;
- each design fact **MUST occupy one row** in that canonical table;
- frame summary, source notes, constraints, and open questions remain sections when appropriate.

The canonical design-fact inventory **MUST NOT** be rendered as section-per-fact content such as `### DF-001`.

---

## File Name

The canonical design-inventory artifact is named `Design-Inventory.md`.

When more than one inventory is kept for the same source, include the frame or date in the file name, for example `Design-Inventory-Cart-Desktop-Default.md`.

---

## Template Structure

```text
# Design Inventory

## Design Inventory Summary

## Design Source / Authority

## Scope

## Frames
    → optional supporting frame table

## Design Facts
    → one canonical design-fact table containing all DF-* rows

## Design Constraints

## Open Questions

## Coverage Summary
```

---

## Canonical Frames Table

| Frame ID | Frame Name | Width | Height | Designed State | Classification | Traceability |
|---|---|---|---|---|---|---|
| FR-001 | <frame name> | <width or Unknown> | <height or Unknown> | <state or Unknown> | Confirmed / Unknown | <Figma frame / design source> |

---

## Canonical Design Facts Table

| Fact ID | Frame | Element / Component | Property | Value | Classification | Traceability |
|---|---|---|---|---|---|---|
| DF-001 | <frame name> | <element> | <property> | <value or Unknown> | Confirmed / Unknown | <Figma node / token / design source> |
| DF-002 | <frame name> | <element> | Typography | <family size weight or Unknown> | Confirmed / Unknown | <Figma node / token / design source> |

### Mandatory Representation Rules

1. `## Design Facts` **MUST contain one canonical Markdown table for the design-fact inventory**.
2. Every design fact **MUST appear as a row in that table**.
3. Do **not** create `### DF-*` or equivalent section-per-fact representations in canonical output.
4. `Classification` **MUST** be `Confirmed` or `Unknown`.
5. `Value` **MUST** be the value read from the design source, or `Unknown`.
6. Unread values **MUST NOT** be invented from the running application, screenshots of the implementation, or generic UI practice.
7. Additional summary tables may supplement the artifact, but **MUST NOT duplicate the design-fact inventory in another representation**.

### Column Rules

| Column | Requirement |
|---|---|
| Fact ID | Stable unique identifier, e.g. `DF-001`. |
| Frame | Design frame or screen that owns the fact. |
| Element / Component | Control, text, container, or component. Use the frame name when the fact belongs to the frame itself. |
| Property | One property family: Frame Size, Hierarchy, Layout, Typography, Color, Spacing, Copy, State, Constraint, or Visibility. |
| Value | Confirmed design value, or `Unknown`. |
| Classification | `Confirmed` or `Unknown`. |
| Traceability | Figma frame, node, token, or other design-source reference. |

### Property Guidance

| Property | Use when recording |
|---|---|
| Frame Size | Frame or artboard width, height, and position when in scope. |
| Hierarchy | Parent/child containment and component identity. |
| Layout | Direction, alignment, gap, padding, size mode, clip, or overflow. |
| Typography | Font family, size, weight, line height, letter spacing, or text alignment. |
| Color | Text, fill, stroke, or effect color. |
| Spacing | Padding, gap, radius, or stated size. |
| Copy | Visible labels, placeholders, messages, or helper text. |
| State | Designed default, success, error, empty, disabled, active, or other shown state. |
| Constraint | Clip content, fixed artboard, missing font, or other design constraint. |
| Visibility | Presence, absence, or hidden fill/effect. |

Use one primary property per row whenever practical.

---

## Section Descriptions

| Section | Description |
|---|---|
| Design Inventory Summary | Overview of the inspected frames and what was read. |
| Design Source / Authority | Identify Figma URL, Inspect access, and node identity. Record every gap against a requirement when both exist. |
| Scope | Frames, viewports, and states in scope. Default to one frame when the request is not expanded. |
| Frames | Supporting frame inventory. |
| Design Facts | Maintain the **single canonical design-fact inventory** in table form. |
| Design Constraints | Constraints read from the design, such as fixed size or missing fonts. |
| Open Questions | Unread values, undesigned states, or source conflicts. |
| Coverage Summary | Summarize inspected frames and known unread items. |

---

## Writing Guidelines

When creating a design inventory:

- Record only values Figma Inspect or another authoritative design source states or that can be read from it.
- Keep live Figma Inspect stronger than a local design brief when Inspect can be read.
- Put Figma node identity in Traceability when Inspect supplies it.
- Do not take tokens from the running application.
- If Figma exists but Inspect cannot be read, keep unread values `Unknown`.
- Do not modify the Figma file.
- Keep unread values as `Unknown`.
- List requirement/design conflicts instead of silently choosing one source.

---

## Expected Output

A completed design inventory should:

- Identify the inspected frames.
- Record confirmed visual and structural facts.
- Keep unread values explicit.
- Support later UI test design and UI verification.
- Contain exactly one canonical design-fact inventory representation.

---

## Validation

Before delivery, verify that:

- `## Design Facts` contains the canonical Markdown table;
- every `DF-*` appears exactly once in the canonical inventory;
- no `### DF-*` or equivalent section-per-fact representation exists;
- every Classification is `Confirmed` or `Unknown`;
- visual values are not invented;
- supporting tables do not duplicate the canonical design-fact inventory.

If any mandatory representation rule fails, the artifact is **not canonical-format compliant** and must be corrected before delivery.

---

## Related Templates

- `UI-Project-Profile.md`
- `Design-Baseline.md`
- `UI-Test.md`
- `UI-Verification-Report.md`
