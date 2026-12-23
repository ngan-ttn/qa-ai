# Bug Verification Workflow

## Purpose

The `bug-verification` workflow defines how a QC verifier works a Bug/Defect ticket like normal manual verification:

1. open the system under test;
2. execute the bug’s described steps;
3. enter/prepare test data when needed;
4. compare observed behavior with expected behavior;
5. for `PASS` / `FAIL` (and equivalent confirm outcomes), comment on the ticket with evidence (image and/or video) and the scenarios actually performed to mark verification done.

It owns hands-on verification orchestration, evidence capture, outcome branching, ticket commenting, and the retest-fix PASS/FAIL status transition. It does not invent evidence, invent root cause, or change code, and it does not change resolution, assignee, or priority unless the user explicitly asks.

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

Assign a **status to each executed scenario** (`PASS` / `FAIL` / `Blocked`) from system observation vs expected, then derive the ticket outcome.

#### `retest-fix` ticket status rule

| Scenario results | Ticket status |
|---|---|
| Every scenario `PASS` | `PASS` |
| At least one scenario `FAIL` | `FAIL` (even if the other scenarios passed) |
| No `FAIL`, but at least one scenario `Blocked` | `Blocked` (do not claim `PASS`) |

#### `confirm-bug`

Assign `Reproduced` / `Not reproduced` / `Blocked` from the observation. The per-scenario `PASS` / `FAIL` aggregation above applies to `retest-fix` only.

### Step 7: Comment with Evidence and Scenarios

For **`PASS` / `FAIL` / `Reproduced` / `Not reproduced`**, post a structured ticket comment made of:

1. **Title line** `[QC verification - Status <Outcome>]`
   - `PASS` → status text in **green**;
   - `FAIL` → status text in **red**;
   - `Blocked` → status text in **yellow** (title `[QC verification - Status Blocked]`);
   - apply color with the tracker's supported rich-text/color markup; if the tracker cannot render color, keep the plain `Status PASS` / `Status FAIL` text and note it;
   - color is defined for `PASS` / `FAIL` / `Blocked` only. For `Reproduced` / `Not reproduced` use the plain outcome text.
2. **Context**: short lines only: `Environment/Build` (build/version and system under test) and `Data used`. Omit the `Data used` line entirely when no test data was used. Do not repeat the mode (the title and status already convey it) or a separate system line.
3. **Scenario table** with one row per scenario actually executed:

   | Column | Content |
   |---|---|
   | `STT` | Sequential number |
   | `Scenario` | What was run, including the key steps and the expected result checked |
   | `Evidence` | The evidence of **that scenario only**, placed **inside this cell** (not in a separate section): image embedded inline, video/file as an attached link. Several items per cell are allowed. Required whenever capture is possible; if capture failed, write the reason in the cell and keep the textual observation |
   | `Status` | `PASS` / `FAIL` / `Blocked` for that scenario (`Reproduced` / `Not reproduced` for `confirm-bug`). `PASS` is green, `FAIL` is red, and `Blocked` is yellow |

   Evidence rules:
   - one row = one scenario = its own evidence; never share one screenshot/video across scenarios unless it genuinely shows both, and then reference it in each row;
   - name each file so it maps to its row (for example `S1-...png`, `S2-...png`);
   - the failing scenario's evidence must show the observed (actual) result;
   - do not add a global evidence list outside the table.

4. **Notes / blockers**, and for `FAIL` the observed vs expected of the failing scenario(s).
5. **Recommended next handling** (see Step 8/9).

For **`Blocked`**, post a comment titled `[QC verification - Status Blocked]` (status text yellow) with the blockers and missing access/info; evidence optional.

#### Comment skeleton

```text
[QC verification - Status PASS]        <- PASS in green
[QC verification - Status FAIL]        <- FAIL in red

Environment/Build: ...
Data used: ...        <- omit this line when no test data was used

| STT | Scenario | Evidence | Status |
|---|---|---|---|
| 1 | ... | [image of scenario 1] [video of scenario 1] [file] | PASS (green) |
| 2 | ... | [image of scenario 2] | FAIL (red) |

Notes / blockers:
- ...

Please re-check the fix: ...        <- FAIL only: closing line asking the dev to re-check
```

### Step 8: Branch Next Actions

#### `retest-fix` + `PASS` (all scenarios `PASS`)

- Comment with the scenario table and evidence.
- Move the ticket to the project's PASS / verified status (see Step 9).

#### `retest-fix` + `FAIL` (at least one scenario `FAIL`)

- Comment with the scenario table and evidence of the failing scenario(s).
- Move the ticket to `Fail` or `Re-Open`, whichever the project uses (see Step 9).
- End the comment with one closing line asking the developer to re-check, for example `Please re-check the fix: the failing scenario(s) above still reproduce.` Do not @mention anyone unless the user names the dev.
- Do not invent root cause.

#### `confirm-bug` + `Reproduced`

- Comment with the scenario table and evidence showing the defect.
- Recommend actionable for triage/dev. No status change unless the user asks.

#### `confirm-bug` + `Not reproduced`

- Comment with the scenario table and evidence of actual behavior.
- Ask reporter for missing environment/data/timing; do not silently invalidate. No status change unless the user asks.

#### Any mode + `Blocked`

- Comment blockers only; do not claim PASS/FAIL. No status change.
- Exception: when the blocker is that the expected behavior is not defined and needs stakeholder confirmation, move the ticket to `Waiting to Confirm` after commenting (see Step 9).

### Step 9: Ticket Update Policy

Always (when authorized/tool-available): post the verification comment and attach/link evidence.

**Status transition for `retest-fix`** (authorized by this workflow):

| Ticket status | Transition |
|---|---|
| `PASS` | Move the ticket to the project's PASS / verified status |
| `FAIL` | Move the ticket to the project's `Fail` or `Re-Open` status, depending on the project |

Rules:

- Resolve the target status from the transitions the tracker actually offers for that ticket/project. Do not invent a status name.
- If the PASS or Fail/Re-Open target is missing or ambiguous, do not guess: keep the comment, ask once which status to use, and report it as pending.
- Post the comment first, then transition. If the transition fails, report the tool blocker and leave the comment in place.
- `confirm-bug` outcomes and `Blocked` do not trigger a transition unless the user explicitly asks, except one case: when the ticket needs stakeholder confirmation (the expected behavior is not defined by any requirement, rule, AC, or accepted design), post the comment first, then move the ticket to `Waiting to Confirm` using the transition the tracker offers. If that status is not offered, report it as pending and do not guess another status.

#### Status reconciliation (verdict already recorded)

When a supplied ticket's most recent QC verification comment (`[QC verification - Status ...]`) already records `PASS`, `FAIL`, or a stakeholder-confirmation `Blocked`, and no later fix handover exists after that comment (no newer dev comment, build, or status change by the dev):

- do not re-verify and do not post a new comment;
- if the ticket status does not match that verdict (for example a transition failed or was applied by mistake), move it to the matching status: `PASS` → the project's PASS / verified status, `FAIL` → `Fail` or `Re-Open`, stakeholder-confirmation `Blocked` → `Waiting to Confirm`;
- use only a transition the tracker offers, and report the ticket in the summary with Outcome `Reconciled`;
- if a newer fix handover exists after the comment, run the normal verification instead.

Only when the user explicitly requests: change resolution, assignee, or severity/priority.

If comment/attachment fails, keep local evidence files and report the tool blocker.

---

## Multiple Tickets in One Request

Use this section when the user supplies two or more tickets (keys, links, or pasted content) in one request.

1. **Intake.** List the tickets exactly as supplied, remove duplicate keys, and fetch each one. The final summary must contain every supplied ticket exactly once.
2. **Route by ticket type.** Bug/Defect tickets use this workflow. Task/Story/Feature tickets use `workflows/ticket-intake`. If the type cannot be read, ask once for that ticket only.
3. **Isolation.** Resolve mode, build, scenarios, evidence, comment, and status transition separately for each ticket. The build comes from that ticket (description, dev comment, or user message for that ticket) and is never carried over from another ticket. Evidence is never shared between tickets; prefix evidence file names with the ticket key (for example `KAN-7-S1-...png`).
4. **No cross-blocking.** A `FAIL`, `Blocked`, missing information, or tool error on one ticket does not stop the other tickets. Record it for that ticket and continue.
5. **Missing information.** When mode or build is missing for some tickets, process the tickets that are ready first, then ask one consolidated question that lists every affected ticket.
6. **Order.** Process in the supplied order, one ticket at a time, because the system under test and the browser are shared. Start each scenario from a clean state.
7. **Authorization.** An explicit request to verify the listed tickets authorizes the comment and the status transition defined by this workflow for those tickets only. Do not write to any ticket that was not listed. Do not infer relations or duplicates between tickets unless the user names them.
8. **Summary.** End with one table, one row per supplied ticket: `Ticket | Mode | Build | Scenarios (PASS / FAIL / Blocked) | Outcome | Status moved to | Comment link or blocker`. The row count must equal the number of supplied tickets, and each scenario count must match the executed scenarios in that ticket's comment. A ticket that only needed status reconciliation (see Step 9) has Outcome `Reconciled`, no new comment, and no scenario counts.

---

## Required Skills

| Skill / capability | Purpose |
|---|---|
| `skills/bug-report-reviewer` | Optional report-quality gate before execution |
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
  - each scenario row carries its own image/video/file evidence in the `Evidence` cell, or its inability to capture is explicitly explained in that cell;
  - a structured ticket comment was posted, or posting failure is explicit;
- no fabricated screenshots/videos/outcomes/root cause were introduced;
- the `retest-fix` PASS/FAIL transition was applied (or its blocker/pending decision is explicit);
- no unauthorized assignee/resolution/priority change was made.
