# UI Design Verification Workflow

## Purpose

The `ui-design-verification` workflow coordinates inspection of an authoritative design source and verification of a running UI against that design.

It orchestrates `skills/ui-design-analyzer` and `skills/ui-design-verifier`. `skills/ui-test-generator` is optional. `skills/acceptance-evidence` is optional when a project requires an evidence pack.

This workflow follows `shared/standards/UI-Design-Verification.md`. A new project adapts by supplying a UI Project Profile. The workflow does not treat the running application as the design oracle, invent visual tokens or tolerances, modify the Figma file, or log defects unless the user asks.

---

## When To Use

Use this workflow when:

- QC needs to test a running UI against Figma or another design source;
- visual properties such as font size, color, spacing, radius, or layout must be checked on the live UI;
- a design inventory is required before or during UI verification;
- existing `UI-*` tests should be executed rather than rewritten.

Do not use it to generate UI tests only, package evidence for an already executed functional suite, verify a bug ticket, or invent undesigned screens.

---

## Input

### Required Input

The workflow requires:

1. a UI Project Profile, or the equivalent required fields: Figma URL, Inspect access, website URL, viewport, and frame scope; and
2. confirmation that the standard path can read Figma Inspect when the project has Figma.

If Figma exists but Inspect cannot be read, or the website cannot be opened, the workflow must stop short of Pass/Fail and surface Blocked. A design spec may be used only when Figma is absent.

### Optional Input

Supporting context may include:

- test account;
- viewport, defaulting to the designed frame size when available;
- in-scope frame or screen, defaulting to one frame when the user has not expanded scope;
- existing Design Inventory;
- existing `UI-*` inventory;
- authorization to generate `UI-*` tests when no inventory exists;
- requirement context;
- project visual tolerance;
- request to package acceptance evidence after execution.

---

## Workflow Flow

```text
UI Project Profile
        ↓
Confirm Figma Inspect Access
        ↓
Design Inventory from Figma Inspect
        ↓
Reuse UI Tests, Generate UI Tests, or Derive UV Checks
        ↓
Inspect Running UI and Compare with Design Inspect
        ↓
UI Verification Report
        ↓
Optional Acceptance Evidence Pack
```

---

## Workflow Steps

### Step 1: Validate Verification Input

Load or create the UI Project Profile. Confirm Figma URL, Inspect access, website URL, viewport or frame size, and in-scope frame. Record missing account, unreadable Inspect, or unreachable environment as blockers. Do not take replacement tokens from the application.

Default to one named frame when the user has not expanded scope.

### Step 2: Inspect the Design

Reuse a valid Design Inventory when it still matches the in-scope Figma Inspect readout. Otherwise execute `skills/ui-design-analyzer` against Figma Inspect.

The design-fact inventory MUST be rendered as the table defined in `shared/templates/Design-Inventory.md`.

Do not modify the Figma file.

### Step 3: Resolve the Check Inventory

Apply the optional Test Planner branch:

- if a matching `UI-*` inventory already exists, reuse it;
- if no inventory exists and the user authorized test generation, execute `skills/ui-test-generator`;
- if no inventory exists and the user did not authorize test generation, continue with Confirmed Design Inventory facts and `UV-*` checks.

Do not rewrite an existing UI inventory.

When `ui-test-generator` runs, the executable inventory MUST remain one canonical Markdown table under `## UI Tests`.

### Step 4: Execute and Compare

Execute `skills/ui-design-verifier` against the running UI.

Open the designed or requested viewport, reach the designed state, inspect the running UI, and compare observed values with the Confirmed Figma Inspect oracle.

Visual diff is supporting evidence. Do not Fail from pixel difference alone unless the project supplied a tolerance.

If a confirmed value cannot be measured, mark the check `Blocked`.

### Step 5: Review Results and Evidence

Validate the UI Verification Report against `shared/checklists/UI-Verification-Review.md`.

When the project requires an evidence pack, execute `skills/acceptance-evidence` after the verification results exist. Do not fabricate evidence files.

Do not log a defect unless the user requested `workflows/bug-logging`. When QC asks to log several approved UI defects from the same screen in one run, file one ticket with the `UI Defects` table.

### Step 6: Validate Workflow Output

Validate that:

- the design oracle is explicit;
- Design Inventory facts are Confirmed or Unknown;
- expected results were not taken from the running application;
- reused `UI-*` IDs were not rewritten;
- `UV-*` checks exist only when no UI inventory was used;
- every in-scope check has Pass, Fail, or Blocked;
- Pass and Fail rows have evidence;
- requirement/design gaps remain visible;
- reported counts reconcile with unique IDs/rows.

---

## Required Skills

| Skill | Purpose |
|---|---|
| `skills/ui-design-analyzer` | Read Figma Inspect and produce a Design Inventory |
| `skills/ui-design-verifier` | Inspect the running UI and compare it with the Figma Inspect oracle |

Conditional skills:

- execute `ui-test-generator` when no matching `UI-*` inventory exists and the user authorized test generation;
- execute `acceptance-evidence` when the project requires an evidence pack after execution.

---

## Required Resources

The participating skills may resolve applicable resources from:

| Resource | Purpose |
|---|---|
| `shared/standards/` | Artifact, output, and execution conventions |
| `shared/standards/UI-Design-Verification.md` | Canonical inspect architecture and project adaptation |
| `shared/templates/UI-Project-Profile.md` | Project-specific Figma, Inspect, website, and viewport inputs |
| `shared/templates/Design-Inventory.md` | Canonical design-fact rendering |
| `shared/templates/UI-Test.md` | Canonical UI test rendering when the planner runs |
| `shared/templates/UI-Verification-Report.md` | Canonical verification-report rendering |
| `shared/templates/Acceptance-Evidence.md` | Evidence pack rendering when required |
| `shared/checklists/UI-Verification-Review.md` | Verification quality controls |
| `shared/checklists/UI-Test-Review.md` | UI test quality controls when the planner runs |

Authoritative project design and requirement evidence overrides generic framework knowledge.

Runtime adapters may use Figma Inspect readers, browser control such as Playwright, CSS inspection, screenshot capture, and visual diff. Those tools do not redefine the QA contract. The standard project path reads Figma Inspect for the oracle and inspects the running UI for observed values. In this repository the local Playwright adapter is `tools/playwright-ui`.

---

## Output

The workflow produces:

- Design Inventory — canonical hybrid + table-oriented design facts under `## Design Facts`
- UI Tests — only when the planner branch runs
- UI Verification Report — canonical hybrid + table-oriented results under `## Verification Results`
- Acceptance Evidence Pack — only when required after execution

The workflow does not modify Figma, rewrite an existing UI inventory, invent tolerances, or approve release readiness.

---

## Validation

The workflow is complete when:

- the design source and website are explicit;
- Design Inventory and Verification Report use their canonical tables;
- visual expected results come from the design oracle;
- unknown design values remain Unknown or Blocked;
- evidence exists for Pass and Fail rows;
- optional planner and evidence stages ran only when authorized or required;
- reported counts reconcile with unique IDs;
- output satisfies the participating skills and applicable shared standards/templates.
