# UI Test Generator

## Purpose

The `ui-test-generator` skill transforms authoritative UI and design context into structured UI-specific test coverage.

It specializes QA test design for visible interface behavior and visual properties while preserving generic scenario and testcase ownership in `scenario-generator` and `testcase-generator`.

Figma, design specs, mockups, and equivalent UI sources are valid authoritative inputs. When a design source exists before a detailed requirement, this skill may derive basic UI scenarios and executable UI tests from what the design actually shows.

---

## Capability

```text
Figma / Design Spec / UI Context
        ↓
Establish UI Scope and Source Authority
        ↓
Inventory Screens, States, and Components
        ↓
Extract Visible Copy, Layout, and Visual Tokens
        ↓
Derive UI Flow and Visual Checks
        ↓
Keep Unspecified Values Out of Executable Rows
        ↓
Structured UI Test Model
```

The capability produces UI scenarios, visual checks, or detailed UI test definitions according to the requested output contract. It remains UI-specific rather than becoming a second generic testcase generator.

---

## When To Use

Use this skill when:

- Figma or another design source is available and UI coverage is required;
- a project requires verification of visual properties such as font size, color, spacing, radius, or layout;
- screens, component states, visible messages, or responsive frames need dedicated UI tests;
- design exists before a detailed requirement and QC must define basic UI scenarios/test cases from the design;
- generic functional cases need UI-specific expansion against a design oracle;
- a design source and a requirement both exist and UI/design conflicts must be preserved rather than silently reconciled.

Do not use this skill to replace generic functional testcase generation, API test design, or SQL validation.

---

## Input

### Required Input

At least one authoritative UI source, such as:

- Figma file, frames, components, or design tokens;
- design specification that records screens, states, copy, layout, or visual values;
- UI mockup or prototype supplied as project context;
- structured requirement or acceptance criteria that require UI/visual verification and identify the design oracle.

When Figma is the only available source, treat the visible design as the UI oracle for basic UI tests. Do not wait for a later requirement before recording what the design shows.

### Optional Input

- Structured Requirement Analysis;
- Structured Business Rule Model;
- Structured Risk Analysis;
- Structured Design Inventory from `ui-design-analyzer`;
- generic Test Scenario/Test Case models;
- design tokens, style guides, or component libraries;
- viewport/breakpoint requirements;
- accessibility or localization UI requirements when supplied;
- existing UI tests for reuse/duplication checks;
- project rules for visual tolerance, if any.

Observed screenshots of an implementation must not override an authoritative design source. If design and requirement disagree, record the conflict and do not silently choose one side. Those gaps belong in the review so QC can verify against both documents after the sources are updated.

---

## Processing

### Step 1 — Establish UI Scope and Source Authority

Identify the design source, screens/frames in scope, viewports, states, and whether a requirement also exists.

Classify source authority:

- live Figma Inspect, when readable, is authoritative for visible UI structure, copy, component states, layout, and stated visual tokens;
- a Design Inventory produced from that Inspect readout may be consumed instead of re-reading Figma ad hoc;
- another supplied design source is authoritative only when Figma is absent;
- a requirement remains authoritative for business rules, thresholds, persistence, timing, and other non-visual behavior unless the design itself states that behavior;
- when Figma exists before a detailed requirement, Figma may ground basic UI flow and visual expected results for what it shows;
- missing visual values remain Unknown. Do not invent font size, color, spacing, or copy from generic UI practice or from a compressed screenshot.

### Step 2 — Inventory Screens, States, and Components

For each in-scope frame or screen, identify:

- screen/frame name and viewport;
- visible components and controls;
- default, success, error, empty, disabled, locked, and other designed states;
- navigation or destination shown by the design;
- responsive or mobile variants.

Do not invent undesigned states. If a requirement mentions a state that Figma does not show, keep that gap visible.

### Step 3 — Extract Visible Copy, Layout, and Visual Tokens

Capture only values the design source states or that can be read from the supplied Figma/design artifact:

- labels, placeholders, button text, messages, and helper text;
- layout order and containment, such as a control remaining inside a card;
- typography: font family, size, weight, line height, color;
- color tokens for text, background, border, success, and error;
- spacing, padding, gap, radius, and size when stated;
- visibility or enabled/disabled appearance when shown.

If a value is not stated and cannot be read from the design source, leave it Unknown. Do not sample approximate colors or sizes from a screenshot and present them as confirmed tokens.

### Step 4 — Derive Basic UI Flow Coverage

When the design shows a user-visible flow, derive basic UI scenarios and tests for:

- opening the designed screen;
- using the visible controls;
- reaching each designed state;
- seeing the designed message, copy, or destination;
- switching designed navigation or viewport variants.

Keep these tests at the design's abstraction level. Do not add backend rules, counters, lock duration, or other mechanisms that the design does not show.

### Step 5 — Derive Visual Property Coverage

When the project requires visual checks, or when the design source states visual tokens, derive checks for the properties that are actually specified, such as:

- font size, family, weight, and text color;
- background, border, and state colors;
- spacing, padding, gap, radius, and control size;
- alignment, containment, and overflow against the designed layout;
- responsive layout at the designed viewport.

Assert exact design values unless the project supplies an authoritative tolerance. Do not invent a default pixel or color tolerance.

### Step 6 — Separate Functional Behavior from Visual Checks

Generic business behavior remains owned by `testcase-generator` when a requirement/rule oracle exists.

This skill adds UI-specific value:

- design-traceable visual assertions;
- frame/state/viewport coverage;
- visible copy and layout checks;
- basic UI flow tests when Figma is the available source.

Do not duplicate a generic functional case unless the UI test adds a design-specific assertion.

### Step 7 — Define Observable UI Assertions

Specify checks a tester can observe or measure against the design source:

- visible text and state;
- presence, order, and containment of controls;
- measured or inspected visual properties when those properties are in scope;
- viewport/frame used for the check.

If the source does not define how a visual property is measured, keep the assertion at the design value and record the measurement method as an execution dependency rather than inventing a tool or CSS selector.

### Step 8 — Produce Structured UI Test Model

Organize stable IDs, screen/frame, element, check type, steps, expected UI result, priority, and traceability in the canonical rendering defined below.

Keep clarification-dependent visual values outside executable `UI-*` rows.

---

## Output

The canonical rendering follows `shared/templates/UI-Test.md` and uses a **hybrid + table-oriented document**.

### Mandatory Canonical Representation

The complete executable UI test inventory MUST be rendered as **one canonical Markdown table under `## UI Tests`**.

- Each executable `UI-*` MUST occupy one row.
- Do NOT render `### UI-*` or other section-per-test blocks.
- Do NOT create a separate step table for each UI test.
- Ordered steps MUST remain inside the `Test Steps` cell using numbered text separated by `<br>`.
- Clarification-dependent UI checks without an authoritative visual oracle MUST remain outside the executable `UI-*` inventory.

The executable inventory uses these canonical columns:

| UI Test ID | Screen / Frame | Element / Component | Check Type | Viewport / State | Preconditions / Setup | Test Steps | Expected Result | Priority | Traceability |
|---|---|---|---|---|---|---|---|---|---|

The UI test table must preserve:

- stable UI Test ID;
- Figma/design/requirement traceability;
- screen or frame identity;
- element or component under check;
- check type;
- viewport and designed state;
- case-specific preconditions/setup;
- ordered executable steps;
- observable expected UI result, including exact visual values when those values are confirmed;
- priority;
- uncertainty without inventing visual values.

---

## Markdown Table Integrity Gate

Before delivery, validate the entire artifact against the canonical representation rules:

- The UI Tests section MUST contain exactly one canonical executable UI test inventory table.
- The header row, separator row, and every data row MUST contain the same number of cells.
- The UI test table MUST have exactly the 10 canonical columns in the order shown above.
- Every column boundary MUST be represented by a pipe character; never concatenate adjacent column labels into one header cell.
- Ordered steps may use HTML line breaks inside a cell, but MUST NOT create nested tables or additional UI test rows.
- Supporting inventory tables MUST also have valid, matching cell counts across header, separator, and data rows.
- Correct all malformed tables before delivery. An artifact that fails this gate is not canonical-format compliant even if its intended meaning is recoverable.

## Dependencies

| Resource | Purpose |
|---|---|
| `shared/standards/` | Output and documentation conventions |
| `shared/templates/UI-Test.md` | Canonical UI test structure and rendering |
| `shared/checklists/UI-Test-Review.md` | UI test quality controls |
| `shared/knowledge/qa/` | Generic QA principles |
| `shared/knowledge/testing-techniques/` | Preserve scenario design intent |
| `shared/knowledge/domain/` | Business semantics when relevant |

Figma access, design inspection, and visual measurement tools are runtime capabilities. This skill defines the QA contract; it does not require a specific design tool.

---

## Consumers

The output may be consumed by:

- UI-focused QA execution;
- `ui-design-verifier` when executing UI checks against a running UI;
- `coverage-reviewer` when reviewing UI/design coverage;
- `testcase-generator` when generic cases need a design reference;
- `regression-impact` as existing UI coverage evidence;
- workflows that generate or review UI test coverage;
- future platform adapters and deterministic exporters.

---

## Limitations

This skill does not:

- redefine generic scenario/testcase generation;
- invent undesigned screens, states, copy, or visual tokens;
- treat a requirement-only business rule as a visual property;
- execute the application or perform visual comparison;
- choose a visual-diff tool, CSS selector, or inspection method that the project did not supply;
- override a conflicting requirement by silently preferring Figma, or the reverse;
- generate accessibility, localization, or brand-compliance coverage that the source does not require;
- replace API or SQL specialization.

---

## Validation

The output should be validated to ensure:

- `## UI Tests` contains one canonical executable UI test table;
- every executable `UI-*` appears exactly once as a row in that inventory;
- no `### UI-*`/section-per-test rendering exists;
- each UI test maps to a supported design frame, stated visual token, visible UI behavior, or explicit assumption;
- font size, color, spacing, and other visual expected results come from the design source or another authoritative project input;
- undesigned or unstated visual values are not invented;
- Figma-only sources produce basic UI tests only for what the design shows;
- requirement/design conflicts remain visible;
- generic functional cases are not duplicated without UI-specific value;
- clarification-dependent visual checks without an authoritative oracle are excluded from executable rows;
- all reported UI test counts reconcile with actual unique IDs/rows;
- the canonical UI test table remains readable and export-friendly.
