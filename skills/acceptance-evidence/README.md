# Acceptance Evidence

## Purpose

The `acceptance-evidence` skill packages image and video evidence for executed test cases when a project requires that evidence for acceptance.

It owns evidence-to-testcase mapping, scenario-grouped capture, and completeness against the defined executable inventory. It does not rewrite the current testcase suite, invent expected results, fabricate evidence files, or approve project acceptance.

Acceptance evidence answers whether every defined executed case has reviewable proof. That question is different from smoke selection, bug-verification comments, and regression scope.

---

## Capability

```text
Defined Test Inventory + Execution Results + Evidence Files
        ↓
Establish Acceptance Objective and Evidence Requirement
        ↓
Load Every Defined Executable Test Case
        ↓
Allow Scenario-Grouped Execution Without Dropping Cases
        ↓
Map Image / Video Evidence to Each Executed Test Case
        ↓
Record Missing Execution or Missing Evidence
        ↓
Structured Acceptance Evidence Pack
```

The current testcase suite remains the source of truth. Completeness is counted at defined test-case ID level.

---

## When To Use

Use this skill when:

- a project requires image or video evidence for acceptance;
- executed test cases must be packaged with that evidence;
- execution may be grouped by scenario, as long as every defined case remains covered;
- QA needs a completeness check before handing evidence to stakeholders.

Do not use this skill to generate test cases, select a smoke subset, verify a bug ticket, or execute tests.

---

## Input

### Required Input

At least:

- an existing confirmed executable inventory, such as `TC-*` cases, and any in-scope `E2E-*`, `UI-*`, or `API-*` artifacts; and
- execution results for those cases, from `## Execution History` or a Phase 18 execution run.

### Optional Input

- an authoritative statement that the project requires acceptance evidence;
- scenario inventory used to group execution;
- captured screenshot or video files;
- build / environment of the executed run;
- Structured Coverage Assessment.

If the project does not state an evidence requirement, record that the pack is optional and do not invent a project policy.

---

## Processing

### Step 1 — Establish Acceptance Objective and Source Authority

Identify the build or acceptance cycle, the defined inventory, and whether the project requires image or video evidence.

Classify:

- the defined executable inventory is authoritative for which IDs must appear;
- execution records are authoritative for whether a case was run and its current status;
- existing evidence files are authoritative for what can be shown;
- a scenario is an execution grouping, not a substitute inventory.

If evidence files are absent, keep that gap explicit. Do not invent screenshots, videos, or file paths.

### Step 2 — Load the Defined Inventory

List every executable ID in the supplied suite.

- Include every defined `TC-*` row.
- Include in-scope `E2E-*`, `UI-*`, or `API-*` IDs only when those artifacts are part of the acceptance inventory.
- Do not drop a case because it is inconvenient to capture, failed, blocked, or pending.
- Do not add IDs that are not in the defined suite.

### Step 3 — Allow Scenario-Grouped Execution

Execution may follow scenarios that cover several cases in one session.

- One scenario video or screenshot set may be referenced by every case that scenario actually executed.
- Each covered case still keeps its own evidence row, status, and execution date.
- A scenario capture covers a case only when that case ID is listed on the row.
- Scenario grouping MUST NOT reduce the inventory to one row per scenario.

### Step 4 — Map Evidence to Executed Cases

For each defined case:

- if the case has no execution result, mark `Missing Execution`;
- if the case was executed and a required image or video exists, mark `Complete` and record the path;
- if the case was executed and required evidence is absent, mark `Missing Evidence`;
- if capture cannot be completed, mark `Blocked` and record the reason.

Evidence for a case is a screenshot **or** a video. A case is not incomplete merely because it has only one of those types. Do not require both screenshot and video for every case.

Choose the evidence type from what the case must prove:

- Use `screenshot` when a still image can show the asserted result, such as a displayed value, message, disabled control, amount, or layout.
- Use `video` when a still image cannot show the asserted behavior clearly. Typical cases include navigation from one screen to another, searching a value, loading, reload, and rapid or timed interaction.
- Use `both` only when the project explicitly requires both screenshot and video for that case.

The Evidence Path of a `Complete` row must point to the file that matches the chosen type. Extra captured files may be kept, but they do not change the required type. Do not treat a note, log, or bug comment as image/video evidence unless the project explicitly accepts that substitute.

### Step 5 — Reconcile Completeness

Count unique defined IDs, unique executed IDs, and unique IDs with complete evidence.

```text
Defined IDs
= Complete + Missing Execution + Missing Evidence + Blocked
```

A pack is complete for acceptance evidence only when every defined ID is `Complete`. Scenario count is not a completeness measure.

### Step 6 — Produce Structured Acceptance Evidence

Organize the inventory, scenario grouping, evidence paths, gaps, and build context in the canonical rendering defined below.

---

## Output

The canonical rendering follows `shared/templates/Acceptance-Evidence.md` and uses a **hybrid document with a table-oriented Evidence Inventory section**.

The evidence inventory should use these canonical columns:

| Evidence ID | Test Case ID | Scenario ID | Execution Date | Status | Evidence Type | Evidence Path | Capture Scope | Completeness |
|---|---|---|---|---|---|---|---|---|

Supporting acceptance context, scenario grouping, gaps, assumptions, and execution notes remain section-based.

The evidence output must make clear:

- which build or acceptance cycle the pack is for;
- which defined IDs must be covered;
- that execution may be grouped by scenario;
- which image or video file supports each executed case, using a screenshot when a still can prove the case and a video when a still cannot;
- which defined cases are missing execution or missing evidence;
- that the current testcase suite was not rewritten;
- uncertainty without inventing evidence or expected results.

---

## Markdown Table Integrity Gate

Before delivery, validate the entire artifact against the canonical representation rules:

- The Evidence Inventory section MUST contain exactly one canonical evidence inventory table.
- The header row, separator row, and every data row MUST contain the same number of cells.
- The evidence table MUST have exactly the 9 canonical columns in the order shown above.
- Every column boundary MUST be represented by a pipe character.
- Supporting tables MUST also have valid, matching cell counts.
- Correct all malformed tables before delivery.

## Dependencies

| Resource | Purpose |
|---|---|
| `shared/standards/` | Output, documentation, and execution conventions |
| `shared/templates/Acceptance-Evidence.md` | Evidence pack structure and canonical rendering |
| `shared/checklists/Acceptance-Evidence-Review.md` | Evidence quality controls |
| `shared/templates/TestCase.md` | Defined inventory and Execution History |
| `shared/standards/Execution.md` | Execution evidence types and run records |

Project acceptance policy and captured files override generic knowledge.

---

## Consumers

The output supports:

- project acceptance review of executed cases;
- `coverage-reviewer` only as execution/evidence completeness context, not as requirement coverage;
- `workflows/acceptance-evidence-packaging`;
- future deterministic reporting/export tooling.

These are optional feedback paths, not a mandatory circular pipeline.

---

## Limitations

This skill does not:

- rewrite or renumber the current testcase suite;
- generate new test cases or expected results;
- invent a project evidence policy;
- fabricate screenshots, videos, or file paths;
- treat a scenario subset as full defined-suite coverage;
- treat smoke scope as acceptance coverage;
- execute tests or capture evidence by itself;
- approve project acceptance.

---

## Validation

Validate that:

- every defined executable ID appears exactly once;
- no evidence row uses a fabricated test-case ID;
- scenario grouping still lists every covered case;
- every `Complete` row has an existing evidence path that matches Evidence Type;
- a case is not marked incomplete solely because it lacks both a screenshot and a video;
- video is used when a still image cannot show the asserted behavior clearly;
- missing execution and missing evidence remain explicit;
- reported counts reconcile exactly with unique defined IDs;
- the canonical evidence table remains scanable;
- the output is actionable without regenerating the testcase suite.
