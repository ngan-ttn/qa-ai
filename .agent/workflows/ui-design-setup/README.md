# UI Design Setup Workflow

## Purpose

The `ui-design-setup` workflow prepares an approved UI suite and design baseline from Figma and project inputs.

It orchestrates `skills/ui-design-analyzer`, `skills/ui-test-generator`, and `skills/coverage-reviewer`. The Design Inventory is the design specification. The workflow does not execute the application, invent visual tokens, approve its own baseline, or log defects.

This workflow follows `shared/standards/UI-Design-Verification.md`. A new project adapts by supplying a UI Project Profile.

---

## When To Use

Use this workflow when:

- a project needs Initial Design Setup before repeatable UI regression;
- Figma, website URL, screen ID, viewport, and environment are available;
- QC must review and approve the UI suite and design baseline.

Do not use it to execute regression, generate generic `TC-*` cases without a requirement, or treat the running application as the design oracle.

---

## Input

### Required Input

1. a UI Project Profile, or the equivalent required fields: Figma URL, Inspect access, website URL, screen ID, viewport, frame scope, and environment; and
2. confirmation that Figma Inspect can be read when the project has Figma.

If Figma exists but Inspect cannot be read, stop at Blocked.

### Optional Input

- requirement source, used only when functional `TC-*` coverage is also required;
- existing Design Inventory or `UI-*` inventory;
- account reference;
- visual tolerance, only when the project supplied one.

---

## Workflow Flow

```text
Validate Input
        ↓
Read Figma Inspect
        ↓
Design Inventory as Design Specification
        ↓
Validate Specification
        ↓
Generate UI Suite
        ↓
Review Coverage
        ↓
Require QC Approval
        ↓
Capture Design Baseline in Review
        ↓
Save Approved Test Suite after QC Approval
```

---

## Workflow Steps

### Step 1: Validate Input

Load or create the UI Project Profile. Confirm Figma URL, Inspect access, website URL, screen ID, viewport, frame scope, and environment. Missing required input stops the workflow.

### Step 2: Read Figma

Read the in-scope frame through Figma MCP or another Inspect reader. Do not modify the Figma file. If Inspect cannot be read, stop at Blocked.

### Step 3: Extract Design Information

Execute `skills/ui-design-analyzer` and record Confirmed / Unknown facts.

### Step 4: Generate Design Specification

Write `Design-Inventory.md`. This inventory is the design specification. Do not create a second specification format. Do not take tokens from the running application.

### Step 5: Validate Specification

Validate the Design Inventory against `shared/templates/Design-Inventory.md` and `scripts/export/validate_ui_verification.py`.

### Step 6: Generate Test Scenarios

Use `skills/ui-test-generator` to derive UI scenarios from the validated Design Inventory. Run `scenario-generator` only when a requirement is also supplied.

### Step 7: Generate Test Cases

Write the executable `UI-*` inventory in `UI-Tests.md`. Run `testcase-generator` only when a requirement is also supplied. Do not invent unstated visual values.

### Step 8: Review Coverage

Execute `skills/coverage-reviewer` against the Design Inventory and UI suite. When a requirement also exists, list every requirement/design gap.

### Step 9: Require Human Approval

Stop and wait for QC approval of the specification, coverage findings, and UI suite. AI MUST NOT approve these artifacts.

### Step 10: Capture and Approve Design Baseline

Write `Design-Baseline.md` with `Approval Status` = `Review`. Capture baseline evidence only after QC approval. AI MUST NOT set `Approved`.

### Step 11: Save Approved Test Suite

After QC approval, keep the approved `UI-Tests.md` and approved baseline as the regression inputs. Do not rewrite expected results from the running UI.

---

## Required Skills

| Skill | Purpose |
|---|---|
| `skills/ui-design-analyzer` | Read Figma Inspect and produce the Design Inventory specification |
| `skills/ui-test-generator` | Generate the `UI-*` suite from the validated specification |
| `skills/coverage-reviewer` | Review UI coverage against the design source and any supplied requirement |

---

## Required Resources

| Resource | Purpose |
|---|---|
| `shared/standards/UI-Design-Verification.md` | Oracle, approval, and runtime rules |
| `shared/templates/UI-Project-Profile.md` | Project inputs |
| `shared/templates/Design-Inventory.md` | Design specification rendering |
| `shared/templates/UI-Test.md` | UI suite rendering |
| `shared/templates/Design-Baseline.md` | Baseline rendering |
| `shared/checklists/UI-Test-Review.md` | UI suite quality controls |

Figma MCP is the design integration layer when available. Another Inspect reader may be used. Runtime tools do not redefine this workflow.

---

## Output

- UI Project Profile
- Design Inventory specification
- UI Tests suite
- Coverage Review
- Design Baseline in `Review` until QC approval

---

## Validation

The workflow is complete when:

- required inputs are explicit;
- the Design Inventory is canonical and source-grounded;
- the UI suite uses one `## UI Tests` table;
- coverage findings are recorded;
- QC approval is requested before baseline approval;
- AI has not marked the baseline `Approved`.
