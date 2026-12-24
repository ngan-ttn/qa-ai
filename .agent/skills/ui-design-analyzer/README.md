# UI Design Analyzer

## Purpose

The `ui-design-analyzer` skill reads an authoritative design source and records the visible UI facts that later design, test, and verification work may consume.

It specializes design inspection. It does not generate UI tests, execute the application, or compare a running UI with the design.

The standard project path is a Figma file whose Inspect values can be read. Design specs, mockups, and equivalent UI sources remain valid when Figma is absent. A weaker brief, including a design note derived from the running app, must not override live Figma Inspect.

Follow `shared/standards/UI-Design-Verification.md`. A new project adapts by supplying `shared/templates/UI-Project-Profile.md`, not by changing this skill.

---

## Capability

```text
Figma / Design Spec / UI Context
        ↓
Establish Design Scope and Source Authority
        ↓
Inventory In-Scope Frames and Viewports
        ↓
Extract Hierarchy, Layout, Typography, Color, Spacing, and States
        ↓
Classify Each Value as Confirmed or Unknown
        ↓
Structured Design Inventory
```

The capability produces a design-fact inventory for the requested frames. It remains inspection-only rather than becoming a second UI test generator.

---

## When To Use

Use this skill when:

- Figma or another design source must be inspected before UI test design or UI verification;
- QC needs confirmed frame size, hierarchy, layout, typography, color, spacing, component state, or design constraints;
- a later skill needs a reusable design inventory instead of re-reading the design ad hoc;
- live Figma and a local design brief both exist and the live design must be treated as the stronger source.

Do not use this skill to generate `UI-*` tests, execute a website, perform visual comparison, or invent visual tokens.

---

## Input

### Required Input

At least one authoritative UI source, such as:

- a Figma file, frame, component, or design token;
- a design specification that records screens, states, copy, layout, or visual values;
- a UI mockup supplied as project context.

When the project has Figma and Inspect is readable, treat Figma Inspect as the UI oracle for visible structure, copy, states, layout, and stated visual tokens. Record the Figma URL and node identity from the project profile when supplied.

### Optional Input

- Figma URL and node or frame identity;
- requested screen or frame scope;
- viewport or breakpoint context;
- a local design brief, used only as supporting context;
- requirement context, used only to record design/requirement gaps.

Observed screenshots of an implementation must not override an authoritative design source. If design and requirement disagree, record the conflict. Do not silently choose one side.

Default scope is one named frame when the user has not expanded the request.

---

## Processing

### Step 1 — Establish Design Scope and Source Authority

Identify the design source, in-scope frames, viewports, and states.

Classify source authority:

- live Figma Inspect, when readable, is authoritative for visible UI structure, copy, component states, layout, and stated visual tokens;
- another supplied design source is authoritative only when Figma is absent;
- a requirement remains authoritative for business rules, thresholds, persistence, timing, and other non-visual behavior unless the design itself states that behavior;
- a local design brief is supporting context when live Figma can be read;
- missing visual values remain Unknown. Do not invent font size, color, spacing, or copy from generic UI practice, from a compressed screenshot, or from the running application.

Do not modify the Figma file.

### Step 2 — Inventory In-Scope Frames

For each in-scope frame, record:

- frame name and identity;
- width and height;
- designed viewport when stated or readable;
- designed state shown by that frame.

Do not invent undesigned frames or states.

### Step 3 — Extract Visible Design Facts

Capture only values the design source states or that can be read from the supplied Figma/design artifact:

- component hierarchy and containment;
- layout properties such as direction, alignment, gap, padding, and size mode;
- typography: family, size, weight, line height, letter spacing, alignment, and text color;
- color tokens for text, fill, stroke, and effects;
- spacing, radius, and control size when readable;
- visible copy, placeholders, and messages;
- designed component states shown on the frame;
- design constraints such as clip content, fixed artboard size, or missing-font warnings.

Read Inspect properties from the selected frame and nodes. Record node identity in Traceability.

If a value is not stated and cannot be read from Inspect or another authoritative design source, leave it Unknown. Do not sample approximate colors or sizes from a screenshot and present them as confirmed tokens. If Figma exists but Inspect cannot be read, keep the unread values Unknown rather than measuring the application.

### Step 4 — Classify Each Recorded Value

Mark each design fact:

- `Confirmed` when Figma Inspect or another authoritative design source directly states or visibly shows it;
- `Unknown` when the value was not read or is not established by the design source.

Do not promote an implementation guess to Confirmed.

### Step 5 — Produce Structured Design Inventory

Organize frames, hierarchy, tokens, states, constraints, and unread items in the canonical rendering defined below.

---

## Output

The canonical rendering follows `shared/templates/Design-Inventory.md` and uses a **hybrid + table-oriented document**.

### Mandatory Canonical Representation

The complete design-fact inventory MUST be rendered as **one canonical Markdown table under `## Design Facts`**.

- Each design fact MUST occupy one row.
- Do NOT render section-per-fact blocks.
- Unread or unstated values MUST appear as `Unknown`, or be listed under Open Questions, rather than invented.

The design-fact inventory uses these canonical columns:

| Fact ID | Frame | Element / Component | Property | Value | Classification | Traceability |
|---|---|---|---|---|---|---|

Supporting frame inventory MAY use the Frames table defined by the template. Supporting tables MUST NOT replace `## Design Facts`.

The design inventory must preserve:

- stable Fact ID;
- frame identity;
- element or component;
- property name;
- recorded value or an explicit Unknown marker;
- classification;
- design-source traceability.

---

## Markdown Table Integrity Gate

Before delivery, validate the entire artifact against the canonical representation rules:

- The Design Facts section MUST contain exactly one canonical design-fact inventory table.
- The header row, separator row, and every data row MUST contain the same number of cells.
- The Design Facts table MUST have exactly the 7 canonical columns in the order shown above.
- Every column boundary MUST be represented by a pipe character.
- Supporting inventory tables MUST also have valid, matching cell counts.
- Correct all malformed tables before delivery.

## Dependencies

| Resource | Purpose |
|---|---|
| `shared/standards/` | Output and documentation conventions |
| `shared/templates/Design-Inventory.md` | Canonical design-inventory structure and rendering |
| `shared/templates/UI-Project-Profile.md` | Project adaptation inputs |
| `shared/standards/UI-Design-Verification.md` | Inspect authority and project-adaptation rules |
| `shared/knowledge/qa/` | Generic QA principles |

Figma Inspect readers are runtime capabilities. This skill defines the QA contract; it does not require one specific MCP or Dev Mode product. When Inspect is unavailable on a Figma project, record the unread values as Unknown or stop with Blocked rather than reading tokens from the application.

---

## Consumers

The output may be consumed by:

- `ui-test-generator` when UI tests are requested from the inspected design;
- `ui-design-verifier` when a running UI is compared with the design;
- `coverage-reviewer` when reviewing UI/design coverage;
- workflows that inspect, design, or verify UI against Figma;
- future platform adapters and deterministic exporters.

---

## Limitations

This skill does not:

- generate `UI-*` tests or rewrite an existing UI inventory;
- execute the application or perform visual comparison;
- invent undesigned screens, states, copy, or visual tokens;
- treat a running application as the design oracle;
- treat a local design brief as stronger than live Figma when live Figma can be read;
- modify the Figma file;
- choose a CSS selector, visual-diff tool, or browser driver.

---

## Validation

The output should be validated to ensure:

- `## Design Facts` contains one canonical design-fact table;
- every Fact ID appears exactly once;
- visual values come from the design source or are marked Unknown;
- implementation screenshots and the running app are not used as token sources;
- unread values remain Unknown;
- requirement/design conflicts remain visible;
- all reported fact counts reconcile with actual unique IDs/rows;
- the canonical design-fact table remains readable and export-friendly.
