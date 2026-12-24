# UI Regression Execution Workflow

## Purpose

The `ui-regression-execution` workflow reruns an approved UI suite against an approved design baseline.

It orchestrates `skills/ui-design-verifier`. Playwright Test is the deterministic execution engine. Playwright MCP is optional for exploratory interaction. The workflow does not change expected results, invent a visual tolerance, auto-approve defects, or log tickets unless QC asks.

This workflow follows `shared/standards/UI-Design-Verification.md`.

---

## When To Use

Use this workflow when:

- an approved `UI-*` suite and approved `Design-Baseline.md` exist;
- a running UI must be rechecked against that baseline;
- QC needs Pass / Fail / Blocked results with evidence.

Do not use it to create the first design baseline, rewrite the approved suite, or approve defects.

---

## Input

### Required Input

1. approved `UI-Tests.md`;
2. approved `Design-Baseline.md`;
3. UI Project Profile or equivalent website URL, viewport, screen ID, and environment.

If the baseline is not `Approved`, or the website cannot be opened, stop at Blocked.

### Optional Input

- runtime locator overlay for Playwright Test;
- project visual tolerance;
- Playwright MCP exploration notes;
- request to package acceptance evidence;
- request to log defects after QC approval.

---

## Workflow Flow

```text
Load Approved Suite and Baseline
        ↓
Validate Execution Configuration
        ↓
Launch Playwright Test
        ↓
Collect DOM, CSS, Geometry, Screenshots, Console, Network
        ↓
Compare Geometry, CSS, and Screenshot Evidence
        ↓
Generate Execution Results
        ↓
Analyze Mismatches
        ↓
Draft Defect Proposals
        ↓
Require QC Approval
        ↓
Generate Regression Report
```

---

## Workflow Steps

### Step 1: Load Approved Test Cases

Load the approved `UI-*` suite. Do not rewrite expected results.

### Step 2: Load Approved Baseline

Load `Design-Baseline.md`. Continue only when `Approval Status` is `Approved`.

### Step 3: Validate Execution Configuration

Confirm website URL, viewport, screen ID, environment, suite path, and baseline path.

### Step 4: Launch Playwright

Run Playwright Test through `tools/playwright-ui`. Use Playwright MCP only when exploratory interaction is needed to reach the designed state.

### Step 5: Execute Approved Tests

Execute every approved `UI-*` row. Do not drop cases. Do not invent locators; if a locator is missing, mark the check Blocked.

### Step 6: Collect DOM, CSS and Geometry

Measure observed copy, computed CSS, and geometry for each check.

### Step 7: Capture Actual Screenshots

Save the actual viewport screenshot as evidence.

### Step 8: Perform Geometry Comparison

Compare measured geometry with the approved oracle.

### Step 9: Perform CSS Comparison

Compare measured CSS with the approved oracle. Compare exactly unless the project supplied a tolerance.

### Step 10: Perform Screenshot Comparison

Compare the actual screenshot with the approved baseline screenshot when one exists. Keep the comparison as evidence. Do not Fail from pixel difference alone unless the project supplied a tolerance.

### Step 11: Collect Console and Network Errors

Record console and network errors as supporting evidence. Do not convert them into design expected results.

### Step 12: Generate Execution Results

Write Pass / Fail / Blocked results with evidence. AI MUST NOT change oracle values to make a check pass.

### Step 13: Analyze Mismatches

Analyze Fail rows against the approved oracle and collected evidence.

### Step 14: Generate Defect Proposals

Draft defect proposals only for Fail rows that have evidence. Do not classify a visual difference as a defect without evidence.

### Step 15: Require QC Approval

Wait for QC approval of defect proposals. Do not file tickets from this step alone.

### Step 16: Generate Regression Report

Write `UI-Verification-Report.md` with the canonical verification table, baseline reference, console/network notes, and defect proposals.

---

## Required Skills

| Skill | Purpose |
|---|---|
| `skills/ui-design-verifier` | Execute the approved UI suite and compare observed results with the approved oracle |

Conditional skills:

- execute `acceptance-evidence` when the project requires an evidence pack;
- execute `bug-report-reviewer` when QC asks to review a defect proposal;
- execute `bug-logging` only when QC asks to file an approved defect.

---

## Required Resources

| Resource | Purpose |
|---|---|
| `shared/standards/UI-Design-Verification.md` | Oracle, comparison, and approval rules |
| `shared/templates/Design-Baseline.md` | Approved baseline contract |
| `shared/templates/UI-Test.md` | Approved suite contract |
| `shared/templates/UI-Verification-Report.md` | Regression report rendering |
| `shared/checklists/UI-Verification-Review.md` | Report quality controls |
| `tools/playwright-ui` | Playwright Test runtime |

---

## Output

- UI Verification Report
- runtime evidence: screenshots, CSS/geometry dumps, console, network, optional visual diff
- defect proposals awaiting QC approval

---

## Validation

The workflow is complete when:

- the approved suite and approved baseline were loaded;
- expected results were not changed;
- every in-scope `UI-*` has Pass, Fail, or Blocked;
- Pass and Fail rows have evidence;
- screenshot comparison did not become an automatic Fail without a project tolerance;
- defect proposals were not filed without QC approval;
- reported counts reconcile with unique IDs.
