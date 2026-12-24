# UI Design Verifier

## Purpose

The `ui-design-verifier` skill executes a running UI against an authoritative design oracle and records Pass / Fail / Blocked results with evidence.

It specializes UI execution and comparison. It does not rewrite the UI test inventory, invent visual tokens, or treat the running application as the expected-result source.

Figma Inspect, or a Design Inventory produced from that Inspect readout, is the visual oracle. The website under test is the system under test. Follow `shared/standards/UI-Design-Verification.md`. A new project adapts through `UI-Project-Profile.md`.

---

## Capability

```text
Design Inventory + Optional UI Tests + Test Environment
        ↓
Establish Verification Scope and Oracle
        ↓
Open the Running UI at the Designed Viewport / State
        ↓
Measure Observable UI Properties
        ↓
Compare Observed Results with the Design Oracle
        ↓
Record Pass / Fail / Blocked with Evidence
        ↓
Structured UI Verification Report
```

The capability produces a verification report for the in-scope checks. It remains execution-and-comparison work rather than becoming a second UI test generator.

---

## When To Use

Use this skill when:

- a running website must be checked against Figma or another design source;
- visual properties such as font size, color, spacing, radius, or layout must be measured;
- an existing `UI-*` inventory should be executed rather than rewritten;
- QC asked to test the UI according to the designed UI, with or without generating a new `UI-*` inventory.

Do not use this skill to design UI tests, invent a visual tolerance, or log a defect ticket unless the user separately requests bug logging.

---

## Input

### Required Input

All of the following:

- an authoritative design oracle: live Figma Inspect, a Design Inventory produced from that Inspect readout, or another supplied design source when Figma is absent;
- a website URL or equivalent running UI;
- viewport or frame size from the design, or an explicit user viewport;
- in-scope screen or frame identity.

### Optional Input

- test account or other access data supplied by the user;
- existing `UI-*` inventory that still matches the design;
- approved `Design-Baseline.md` when regression execution is in scope;
- requirement context, used to keep functional expected results grounded in the requirement;
- project visual tolerance, if supplied;
- Design Inventory from `ui-design-analyzer`;
- UI Project Profile;
- captured screenshots, CSS measurements, or visual-diff files.

If no `UI-*` inventory exists and the user did not authorize test generation, execute checks from confirmed Design Inventory facts. Assign stable `UV-*` IDs to those checks. Do not invent expected values that the design inventory left Unknown.

Observed implementation behavior must not override the design oracle.

---

## Processing

### Step 1 — Establish Verification Scope and Oracle

Identify the website, build or environment, viewport, in-scope frames, and oracle.

Classify:

- Figma Inspect / Design Inventory is authoritative for visible structure, copy, states, layout, and confirmed visual tokens;
- a requirement remains authoritative for business rules and other non-visual behavior;
- the running UI is observed behavior only;
- a project tolerance is used only when the project supplied it.

If the design oracle cannot be read, mark the affected checks `Blocked`. Do not take replacement tokens from the application.

### Step 2 — Select the Check Inventory

- If a matching `UI-*` inventory exists, reuse those IDs and expected results. Do not rewrite the suite.
- If no inventory exists and test generation was authorized, consume the `UI-*` inventory produced by `ui-test-generator`.
- If no inventory exists and test generation was not authorized, derive `UV-*` checks only from Confirmed design facts.

Keep Unknown design facts out of executable expected results. Record them as Blocked or Open Questions.

### Step 3 — Open the Running UI

Open the website at the designed or requested viewport. Put the UI into the designed state required by the check.

If the environment, account, viewport, or designed state cannot be reached, mark the check `Blocked` and record the reason.

### Step 4 — Measure Observable Properties

Measure only what the check requires, using running-UI inspect available to the environment:

- visible copy and state from the DOM;
- CSS or equivalent computed values for font, color, spacing, radius, and size;
- screenshot comparison as supporting evidence.

Compare those observed inspect values with the Confirmed Figma Inspect values. Do not use the application measurement as the expected result.

Visual diff is supporting evidence. Do not Fail a check from pixel difference alone unless the project supplied an authoritative tolerance.

Do not invent a CSS selector, measurement tool, or default pixel/color tolerance when the project did not supply one. If a confirmed design value cannot be measured, mark the check `Blocked` and record the measurement dependency.

### Step 5 — Compare with the Oracle

For each in-scope check:

- `Pass` when the observed UI matches the authoritative expected result;
- `Fail` when the observed UI was measured and does not match the authoritative expected result;
- `Blocked` when reliable comparison cannot complete.

When no project tolerance exists, compare confirmed design values exactly.

When a requirement and Figma disagree, keep the gap visible. Do not silently choose one source.

### Step 6 — Produce Structured UI Verification Report

Organize check IDs, oracle values, observed values, statuses, evidence, and gaps in the canonical rendering defined below.

A Pass or Fail row MUST cite evidence. Do not fabricate screenshots, measurements, or file paths.

Do not log a Jira or OpenProject defect unless the user requested `bug-logging`.

---

## Output

The canonical rendering follows `shared/templates/UI-Verification-Report.md` and uses a **hybrid + table-oriented document**.

### Mandatory Canonical Representation

The complete verification inventory MUST be rendered as **one canonical Markdown table under `## Verification Results`**.

- Each in-scope check MUST occupy one row.
- Do NOT render `### UI-*` or `### UV-*` section-per-check blocks.
- `Check ID` MUST reuse `UI-*` when a UI inventory is in scope, otherwise use `UV-*`.

The verification inventory uses these canonical columns:

| Check ID | Screen / Frame | Element / Component | Check Type | Viewport / State | Oracle | Observed | Status | Evidence | Traceability |
|---|---|---|---|---|---|---|---|---|---|

The report must preserve:

- stable Check ID;
- frame and element identity;
- oracle value from the design or requirement source that owns that check;
- observed value or an explicit Blocked reason;
- status `Pass`, `Fail`, or `Blocked`;
- evidence path or Blocked note;
- traceability to design facts, `UI-*`, or requirement IDs.

---

## Markdown Table Integrity Gate

Before delivery, validate the entire artifact against the canonical representation rules:

- The Verification Results section MUST contain exactly one canonical verification table.
- The header row, separator row, and every data row MUST contain the same number of cells.
- The verification table MUST have exactly the 10 canonical columns in the order shown above.
- Status MUST be `Pass`, `Fail`, or `Blocked`.
- Pass and Fail rows MUST include an evidence path.
- Correct all malformed tables before delivery.

## Dependencies

| Resource | Purpose |
|---|---|
| `shared/standards/` | Output, documentation, and execution-status conventions |
| `shared/templates/UI-Verification-Report.md` | Canonical verification-report structure and rendering |
| `shared/templates/Design-Inventory.md` | Design-oracle inventory when supplied |
| `shared/templates/UI-Test.md` | Existing UI inventory when supplied |
| `shared/checklists/UI-Verification-Review.md` | Verification quality controls |
| `shared/standards/Execution.md` | Canonical execution status vocabulary |
| `shared/standards/UI-Design-Verification.md` | Inspect comparison and project-adaptation rules |
| `shared/templates/UI-Project-Profile.md` | Project adaptation inputs |
| `shared/templates/Design-Baseline.md` | Approved baseline when regression execution is in scope |

Browser control, CSS inspection, screenshot capture, and visual diff are runtime capabilities. This skill defines the QA contract; it does not require one specific driver. Playwright is an allowed runtime adapter, not a canonical dependency. In this repository the local adapter lives at `tools/playwright-ui`.

---

## Consumers

The output may be consumed by:

- `acceptance-evidence` when a project requires an evidence pack for the executed checks;
- `bug-report-reviewer` or `bug-logging` when the user asks to review or file a defect;
- `coverage-reviewer` as execution evidence against UI coverage;
- workflows that verify a running UI against Figma;
- future platform adapters and deterministic exporters.

---

## Limitations

This skill does not:

- rewrite or regenerate the `UI-*` inventory;
- invent visual tokens, copy, or states;
- invent a default visual tolerance;
- treat the running application as the design oracle;
- Fail a check from visual-diff pixels alone without a project tolerance;
- fabricate evidence files;
- log defects unless the user requested bug logging. When QC asks to log several approved UI defects from the same screen in one run, `bug-logging` files one ticket with the `UI Defects` table;
- approve release or acceptance.

---

## Validation

The output should be validated to ensure:

- `## Verification Results` contains one canonical verification table;
- every Check ID appears exactly once;
- expected results come from the design oracle or the owning requirement, not from the application;
- Unknown design facts are not asserted as Pass/Fail oracles;
- Pass and Fail rows have evidence;
- Blocked rows record the blocker;
- visual-diff output is not treated as an automatic Fail without a project tolerance;
- requirement/design conflicts remain visible;
- all reported status counts reconcile with actual unique IDs/rows.
