# UI Design Verification Standard

> Version: 1.0.0  
> Status: Draft  
> Last Updated: 2026-12-24

## Purpose

This standard defines the canonical architecture for verifying a running UI against Figma.

A real project is expected to have a Figma file whose Inspect values can be read. New projects adapt by supplying a project profile. They do not receive a new skill, workflow, or oracle model.

This standard governs source authority, inspect roles, project adaptation, and comparison rules. Skill processing remains owned by `ui-design-analyzer`, `ui-test-generator`, `ui-design-verifier`, and `coverage-reviewer`. Orchestration remains owned by `workflows/ui-design-setup`, `workflows/ui-regression-execution`, and `workflows/ui-design-verification`.

---

## Canonical Architecture

```text
UI Project Profile
  Figma URL · Inspect access · Website URL · Screen ID · Viewport · Frame scope · Environment
        ↓
Figma Inspect Reader          → design oracle
        ↓
Design Inventory              → design specification, Confirmed / Unknown facts
        ↓
UI Test Planner               → UI-* suite
        ↓
Coverage Review               → Covered / Weakly Covered / Gap / Blocked
        ↓
QC approval                   → approved suite + Design Baseline
        ↓
Playwright Test               → observed CSS / DOM / geometry / screenshot / console / network
        ↓
Compare approved oracle with runtime measurements
        ↓
UI Verification Report        → Pass / Fail / Blocked + evidence
        ↓
Defect proposals              → QC approval before bug logging
```

Two inspect surfaces stay separate:

| Surface | Reads | Role |
|---|---|---|
| Figma Inspect | Selected frame, node, layout, type, color, spacing, state | Design oracle |
| Running UI Inspect | Computed CSS, DOM text, visibility, state | Observed result |

The running UI is never the design oracle.

---

## Locked Architecture Principles

These principles are mandatory for UI design setup, verification, and regression.

| Principle | Rule |
|---|---|
| Canonical artifacts | Markdown is the official QA source. |
| JSON | JSON serves runtime, mapping, and execution only. |
| Design oracle | Figma Inspect. |
| Functional / UI oracle | Approved `UI-Tests.md`. Expected results in that suite stay grounded in Figma Inspect or the Design Inventory produced from Inspect. |
| Visual comparison oracle | QC-approved baseline screenshot is the expected image for Pixelmatch. It does not replace unread Inspect values. |
| Locator | Chrome DevTools MCP or another running-UI inspector confirms the element. The overlay stores the mapping for Playwright Test. |
| Execution | Playwright Test. |
| Visual evidence | Pixelmatch. |
| Defect | The Agent proposes. QC decides. |
| Baseline | Do not update a baseline automatically. |
| Regression gate | `workflows/ui-regression-execution` runs only when the UI suite and the design baseline are both `Approved`. |

Three rules MUST NOT be violated:

1. CSS or text measured from the website MUST NOT become the expected design value.
2. A previous DevTools measurement MUST NOT become the oracle for a Playwright assertion.
3. Do not invent a tolerance, mask, or severity when the project has not defined one.

---

## Project Adaptation

A new project MUST supply a UI Project Profile. The profile is operational context, not a second QA framework.

Required profile fields:

- project identity;
- Figma URL;
- confirmation that Figma Inspect can be read;
- website URL;
- screen ID;
- viewport or designed frame size;
- in-scope frame or screen;
- environment.

Optional profile fields:

- node or frame identity;
- test-account reference, never the secret itself in committed artifacts;
- requirement source;
- existing `UI-*` inventory;
- project visual tolerance;
- evidence-pack requirement.

If a required field is missing, stop short of Pass/Fail and surface the gap.

Demo workarounds, local design briefs derived from the running app, and screenshot sampling are not the standard path for a project that has readable Figma Inspect.

---

## Source Authority

Use this order for visual expected results:

1. live Figma Inspect values from the in-scope frame or node;
2. a Design Inventory produced from that Inspect readout;
3. another supplied design source only when Figma is absent.

Use the requirement as the oracle for business rules and other non-visual behavior.

When requirement and Figma disagree, record every gap. Do not silently choose one source.

A local design brief is supporting context when live Figma Inspect can be read. It MUST NOT override Inspect values.

---

## Figma Inspect Rules

When a project has Figma and Inspect is readable:

- read the selected frame and nodes through Inspect;
- record node identity in Design Inventory traceability;
- treat Inspect values for size, layout, typography, color, spacing, radius, copy, and state as eligible for `Confirmed`;
- do not modify the Figma file;
- do not sample approximate tokens from a compressed screenshot;
- do not replace unread Inspect values with values measured on the running UI.

If Figma exists but Inspect cannot be read, mark the affected facts `Unknown` or the verification `Blocked`. Do not invent a fallback oracle.

Figma MCP, Dev Mode, or another Inspect reader are runtime adapters. They do not redefine this standard.

---

## Running UI Inspect Rules

Measure the application with DOM/CSS inspect or an equivalent runtime inspector:

- visible copy and state;
- computed font, color, spacing, radius, and size;
- screenshot or visual diff as supporting evidence.

In this repository, `tools/playwright-ui` is the local Playwright runtime. Playwright Test is the deterministic execution engine. Chrome DevTools MCP is the running-UI explorer for locator confirmation, DOM/CSS debug, and designed-state checks. Pixelmatch produces visual-diff evidence. Playwright MCP remains optional and does not replace Playwright Test. The runtime records observed values only. Another driver may replace it when the same viewport and computed properties can be measured.

Runtime roles:

- Figma MCP or another Inspect reader reads the design oracle;
- Chrome DevTools MCP or another running-UI inspector confirms locators and helps the Agent explore or debug the website;
- the overlay stores confirmed locator and action mapping for repeatable execution;
- Playwright Test executes approved checks and collects measurable results;
- Pixelmatch compares the actual screenshot with the QC-approved baseline screenshot and writes visual evidence;
- Playwright MCP may help the agent explore or operate the UI when available;
- the Cursor Agent orchestrates, analyzes mismatches, and drafts defect proposals;
- QC approves baselines, suites, and defect proposals.

AI MUST NOT change expected values to make a check pass. Runtime MUST NOT treat observed UI as the oracle.

Visual diff MUST NOT become an automatic Fail unless the project profile supplies a tolerance.

If a Confirmed design value cannot be measured, mark the check `Blocked`.

### Runtime availability

Figma MCP, Chrome DevTools MCP, and Playwright MCP are runtime connectors. When Figma MCP is unavailable, another Inspect reader may be used. If Figma exists and Inspect cannot be read, setup and verification stop at `Blocked`. Playwright Test remains the repeatable execution engine when Chrome DevTools MCP or Playwright MCP is unavailable. Missing MCP connectors do not authorize sampling the application as the design oracle. A DevTools dump remains observed evidence.

---

## Comparison Rules

- Compare Confirmed Inspect values exactly when the project supplies no tolerance.
- Keep `Unknown` design facts out of Pass/Fail oracles.
- Reuse `UI-*` when a matching inventory exists.
- Generate `UI-*` only when the user authorizes the planner.
- Otherwise verify Confirmed design facts with `UV-*`.
- Playwright assertions use the approved `UI-*` expected result, not a prior DevTools measurement.
- Pixelmatch uses the QC-approved baseline screenshot as the expected image.
- Apply a visual tolerance or mask only when the project defined one.
- Pass and Fail rows require evidence.
- Propose a defect only with evidence. Record severity only when the project defined a severity scale.
- Do not log defects unless the user requests bug logging.

---

## Workspace Placement

Canonical projects store UI verification sources and artifacts under the feature workspace defined by `Workspace.md`:

```text
source/supporting/          Figma URL snapshot, UI Project Profile
artifacts/                  Design-Inventory.md, UI-Tests.md, Design-Baseline.md, UI-Verification-Report.md
executions/ or Evidence/    screenshots, CSS dumps, geometry, visual diff, console, network
```

A project-specific layout may rename folders. It MUST NOT change source authority or invent a second oracle.

---

## Related Contracts

- `shared/templates/UI-Project-Profile.md`
- `shared/templates/Design-Inventory.md`
- `shared/templates/Design-Baseline.md`
- `shared/templates/UI-Test.md`
- `shared/templates/UI-Verification-Report.md`
- `skills/ui-design-analyzer/README.md`
- `skills/ui-design-verifier/README.md`
- `workflows/ui-design-setup/README.md`
- `workflows/ui-regression-execution/README.md`
- `workflows/ui-design-verification/README.md`
