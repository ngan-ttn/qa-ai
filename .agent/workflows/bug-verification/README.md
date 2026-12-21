# Bug Verification Workflow

## Purpose

The `bug-verification` workflow defines how a QC verifier works a Bug/Defect ticket like normal manual verification:

1. open the system under test;
2. execute the bug’s described steps;
3. enter/prepare test data when needed;
4. compare observed behavior with expected behavior;
5. for `PASS` / `FAIL` (and equivalent confirm outcomes), comment on the ticket with evidence (image and/or video) and the scenarios actually performed to mark verification done.

It owns hands-on verification orchestration, evidence capture, outcome branching, and ticket commenting. It does not invent evidence, invent root cause, change code, or auto-transition ticket status unless the user explicitly asks.

---

## When To Use

Use this workflow when:

- a Bug/Defect must be confirmed or retested by QC on a real system;
- verification requires following ticket steps, entering data, and checking expected results;
- `PASS` / `FAIL` comments must include evidence and executed scenarios.

Do not use this workflow when:

- the ticket is a Task/Story/Feature needing test design (`ticket-intake` Path A / `testcase-generation`);
- QC observed a new defect and wants a new Jira or OpenProject ticket (`workflows/bug-logging`);
- only report-quality review is requested with no system verification (`bug-report-reviewer` alone);
- the goal is coverage review or regression scope selection.

---

## Verification Modes

| Mode | Meaning | Primary outcomes |
|---|---|---|
| `confirm-bug` | Confirm whether the reported defect is reproducible | `Reproduced` / `Not reproduced` / `Blocked` |
| `retest-fix` | Retest after a claimed fix (normal QC verify-done) | `PASS` / `FAIL` / `Blocked` |

If mode is ambiguous, ask once. Do not assume `retest-fix` unless the user/ticket explicitly asks to verify a fix.

### Outcome meaning

| Mode | Outcome | Meaning |
|---|---|---|
| `confirm-bug` | `Reproduced` | Following ticket steps on the system, the reported failure was observed |
| `confirm-bug` | `Not reproduced` | Steps and data were executed; reported failure was not observed |
| `confirm-bug` | `Blocked` | Could not complete verification |
| `retest-fix` | `PASS` | On the target build, expected fixed behavior is observed; reported failure no longer appears |
| `retest-fix` | `FAIL` | After executing verification scenarios, the defect behavior still appears / expected fixed behavior is not met |
| `retest-fix` | `Blocked` | Could not complete retest |

Do not invent an outcome. Observation on the real system (or an explicit blocker) is required.

---

## Input

### Required Input

- Bug/Defect ticket URL, key, or pasted content with enough information to attempt system verification, **or** explicit blockers that justify `Blocked`.

### Optional Input

- Verification mode (`confirm-bug` / `retest-fix`);
- system URL / app entry point / environment / build;
- account/role credentials or test users;
- seed/test data if not fully specified in the ticket;
- fix reference for `retest-fix`;
- authorization to post comments, attach evidence, or change ticket fields;
- project-id / feature-id for workspace persistence.

---

## Workflow Flow

```text
Bug ticket
        ↓
Ingest + register source
        ↓
Resolve mode: confirm-bug | retest-fix
        ↓
(optional) bug-report-reviewer
        ↓
Prepare QC verification plan
  (system, steps, data, expected, scenarios)
        ↓
Open system and execute as QC
  → follow bug steps
  → input/prepare data as needed
  → capture UI/state evidence
  → compare observed vs expected
        ↓
Classify outcome
        ↓
PASS/FAIL (or Reproduced/Not reproduced):
  comment + image/video evidence + scenarios executed
Blocked:
  comment blockers (evidence optional)
```

---

## Workflow Steps

### Step 1: Ingest Ticket

Fetch or accept pasted bug content. Persist/register as workspace source when a feature workspace is used.

### Step 2: Resolve Verification Mode

Set `confirm-bug` or `retest-fix`. Record environment/build/system under test.

### Step 3: Optional Report-Quality Gate

Execute `skills/bug-report-reviewer` when steps/expected/actual/environment/data look incomplete.

- If the report is not actionable for system execution, classify `Blocked` and comment gaps.
- Do not invent missing steps, data, or expected results.

### Step 4: Prepare QC Verification Plan

Build an executable plan from the ticket:

| Plan item | Source |
|---|---|
| System entry (URL/app/module) | Ticket / project context |
| Environment / build | Ticket / user |
| Account / role | Ticket or prepared test account |
| Test data | Ticket data; if incomplete but inferable only as logical placeholders, state what was entered |
| Ordered steps | Bug description / repro steps |
| Expected result | Ticket expected / fixed behavior |
| Verification scenarios | At least the primary repro scenario; add closely related negative/boundary checks only when needed to conclude PASS/FAIL and when still grounded in the bug scope |

List the scenarios that will be executed **before** running them. Do not silently expand into unrelated regression suites.

### Step 5: Execute Like Normal QC Verify

Perform hands-on verification on the real system (browser, desktop app, device, or equivalent runtime):

1. **Open the system** to the relevant entry point/module.
2. **Set preconditions** (login, role, existing records, feature flags) as required by the ticket.
3. **Input / prepare data** when the scenario needs it. Prefer ticket-specified data; if the ticket omits values but execution requires them, use clearly recorded logical test data and state exactly what was entered. Do not invent business-valid values that change the oracle.
4. **Execute steps in order** from the bug description / verification plan.
5. **Observe actual result** at each material checkpoint.
6. **Compare with expected**:
   - `retest-fix`: expected = fixed/correct behavior from ticket/AC;
   - `confirm-bug`: expected vs reported actual as written on the ticket.
7. **Capture evidence** while executing:
   - screenshots of key screens/state;
   - and/or short screen recording/video of the failing or passing flow;
   - optional logs/network/DB only when visible and relevant.
8. Repeat for each planned verification scenario. Record which scenarios were run and their individual observed results.

If access, build, data, or unclear steps prevent execution, stop as `Blocked`.

### Step 6: Classify Outcome

Assign exactly one outcome for the active mode, based on system observation vs expected.

### Step 7: Comment with Evidence and Scenarios

For **`PASS` / `FAIL` / `Reproduced` / `Not reproduced`**, post a structured ticket comment that includes:

1. **Outcome** (`PASS` / `FAIL` / `Reproduced` / `Not reproduced`)
2. **Mode** + environment/build/system
3. **Verifier** / runtime
4. **Scenarios executed** (checklist of what was run to verify this bug)
5. **Data used** (summary of inputs entered)
6. **Observed vs expected**
7. **Evidence**: attached/linked images and/or video (required for PASS/FAIL whenever capture is possible; if capture failed, state why and keep textual observation)
8. **Recommended next handling** (do not auto-change status unless user asks)

For **`Blocked`**, comment blockers and missing access/info; evidence optional.

#### Comment skeleton

```text
[Bug verification]
Outcome: PASS | FAIL | Reproduced | Not reproduced | Blocked
Mode: retest-fix | confirm-bug
Environment/Build: ...
System: ...

Scenarios executed:
1. ...
2. ...

Data used:
- ...

Steps performed:
1. ...
2. ...

Expected:
- ...

Observed:
- ...

Evidence:
- screenshot/video: ...

Notes / blockers:
- ...
```

### Step 8: Branch Next Actions

#### `retest-fix` + `PASS`

- Comment with scenarios + image/video evidence.
- Recommend verify-done / ready to close per project process.
- Do not auto-close unless the user asks.

#### `retest-fix` + `FAIL`

- Comment with scenarios + image/video evidence of the failure.
- Recommend keep open / reopen / return to dev with evidence.
- Do not invent root cause.

#### `confirm-bug` + `Reproduced`

- Comment with scenarios + evidence showing the defect.
- Recommend actionable for triage/dev.

#### `confirm-bug` + `Not reproduced`

- Comment with scenarios + evidence of actual behavior.
- Ask reporter for missing environment/data/timing; do not silently invalidate.

#### Any mode + `Blocked`

- Comment blockers only; do not claim PASS/FAIL.

### Step 9: Ticket Update Policy

Always (when authorized/tool-available): post the verification comment and attach/link evidence.

Only when the user explicitly requests: change status, resolution, assignee, or severity/priority.

If comment/attachment fails, keep local evidence files and report the tool blocker.

---

## Required Skills

| Skill / capability | Purpose |
|---|---|
| `bug-report-reviewer` | Optional report-quality gate before execution |
| QC/runtime execution (browser, app, device, computer-use) | Open system, enter data, run steps, capture evidence |
| Ticket tool (Jira/OpenProject/etc.) | Fetch ticket, comment, attach evidence |

`testcase-generation` is out of scope unless the user separately asks for test design from the bug.

---

## Required Resources

| Resource | Purpose |
|---|---|
| `skills/bug-report-reviewer` | Report completeness/reproducibility review |
| `shared/knowledge/qa/` | Defect evidence / reporting boundaries |
| `shared/standards/Workspace.md` | Source registration when used |
| `shared/standards/Execution.md` | Optional local execution evidence shape |
| Ticket platform tool | Comment + attachments |

---

## Output

- Optional Structured Bug Report Review
- QC verification record:
  - mode, system/environment/build
  - scenarios executed
  - data used
  - steps performed
  - expected vs observed
  - outcome
  - evidence files/links (image/video)
  - blockers / recommendations
- Ticket comment (+ attachments) for PASS/FAIL/Reproduced/Not reproduced
- Recommended next actions (applied only when authorized)

---

## Validation

The workflow is complete when:

- mode was resolved;
- verification was attempted on the real system, or `Blocked` is justified;
- exactly one valid outcome was recorded;
- for `PASS` / `FAIL` / `Reproduced` / `Not reproduced`:
  - scenarios executed are listed;
  - expected vs observed is stated;
  - image and/or video evidence is attached/linked, or inability to capture is explicitly explained;
  - a structured ticket comment was posted, or posting failure is explicit;
- no fabricated screenshots/videos/outcomes/root cause were introduced;
- no unauthorized status/assignee/resolution change was made.
