# Bug Ticket Conventions

Use this rule whenever an agent **logs a new bug** (`workflows/bug-logging`) or **posts a verification comment / changes ticket status** (`workflows/bug-verification`) on Jira, OpenProject, or another tracker.

The workflows and `shared/templates/Bug-Report.md` stay canonical for full detail. This rule only pins the invariants so they are not lost when a workflow is not loaded.

## Logging a New Bug

Owner: `workflows/bug-logging`, template `shared/templates/Bug-Report.md`.

- Title format: `[environment][module - screen] - Defect Summary`.
- Body sections in order: Environment (Build, Browser), Preconditions, Steps to Reproduce, Actual Result (with evidence), Expected Result.
- Exception: several QC-approved UI defects from the same screen in one run share one ticket. Keep Environment and Preconditions, then one `UI Defects` table with columns `STT | Screen | Steps/Actual | Expected`. `Screen` records the supplied screen name. `Steps/Actual` and `Expected` must include the full information and the corresponding image or video evidence. This table is for logging only.
- Expected Result comes from a requirement or test case. If none is supplied, record it as a gap or ask; do not invent it.
- Ticket fields:
  - Reporter: the QC's own tracker account. The display name follows the tracker and project (for example `Ngan Nguyen` or `Ngân Nguyễn`); do not force one spelling.
  - Priority: exactly one of `Critical` / `High` / `Medium` / `Low`, with a one-line reason. The agent decides it from the Priority Assignment table in the template.
  - The same four priority values are used by the `Bug Priority` column in the test-case export workbook (`export-conventions.md`).
  - Layer: `FE` or `BE` only when it can be determined; otherwise leave it empty and add no Layer label. Platform: `WEB` or `MB`.
  - Labels: only labels that already exist in the target tracker/project; otherwise leave empty. Never invent a label.
- On Jira, set these in the ticket's Details, not in the description: Priority on the Priority field; Layer (only when determined) and Platform as labels (`FE`/`BE`, `WEB`/`MB`) because the project has no Layer/Platform field. These two labels are the only labels added without checking the existing list. Do not repeat the ticket fields in the body.
- If Priority or Platform cannot be judged from the observation, ask once instead of guessing. If Layer cannot be determined, omit it and its label; do not guess and do not ask.
- Never fabricate evidence, root cause, severity, or duplicate links. Without a connected tracker the result is `Draft`, not `Logged`.

## Verifying a Bug and Commenting

Owner: `workflows/bug-verification`.

- Comment title: `[QC verification - Status PASS]` (status text green), `[QC verification - Status FAIL]` (status text red), or `[QC verification - Status Blocked]` (status text yellow). If the tracker cannot render color, keep plain text and note it. Color is defined for PASS/FAIL/Blocked only.
- Comment body: Environment/Build and Data used (short lines; no mode or separate system line; omit Data used when no test data was used), a scenario table, notes/blockers. For FAIL, end with one line asking the dev to re-check (no @mention unless the user names the dev).
- Scenario table columns: `STT | Scenario | Evidence | Status`.
- Each row's `Evidence` cell holds the image/video/file of **that scenario only**. No shared evidence section outside the table. If capture is impossible, write the reason in the cell.
- Each scenario gets its own status (`PASS` / `FAIL` / `Blocked`). In the Status cell, `PASS` is green, `FAIL` is red, and `Blocked` is yellow, matching the comment title.

## Ticket Status for `retest-fix`

| Scenario results | Ticket status | Transition |
|---|---|---|
| All `PASS` | `PASS` | Move to the project's PASS / verified status |
| Any `FAIL` | `FAIL` | Move to the project's `Fail` or `Re-Open` status, whichever the project uses |
| No `FAIL`, some `Blocked` | `Blocked` | No transition; do not claim `PASS` |

- Post the comment first, then transition.
- The target status must be one the tracker actually offers for that ticket/project. If it is missing or ambiguous, ask once and report it as pending; do not guess a status name.
- `confirm-bug` outcomes (`Reproduced` / `Not reproduced`) and `Blocked` do not transition status unless the user explicitly asks.
- Exception: a ticket that needs stakeholder confirmation (its expected behavior is not defined by any requirement, rule, AC, or accepted design) moves to `Waiting to Confirm`, both when it is logged and when a verification ends `Blocked` for that reason. Comment first, then transition; use only a transition the tracker offers.
- Status reconciliation: when a supplied ticket's latest QC verification comment already records PASS, FAIL, or a stakeholder-confirmation Blocked and no fix handover came after it, do not re-verify or re-comment. If the status does not match the verdict, move it to the matching status (PASS → verified/Done, FAIL → Fail/Re-Open, stakeholder Blocked → `Waiting to Confirm`) and report it as `Reconciled`.
- Resolution, assignee, and priority change only when the user explicitly asks.

## Several Tickets in One Request

- Each ticket is handled on its own: own mode, build, scenarios, evidence, comment, and status. Never carry a build, evidence, or result from one ticket to another.
- One ticket failing, being `Blocked`, or hitting a tool error does not stop the others.
- Write only to the tickets the user listed. Do not infer relations or duplicates between them.
- Finish with one summary table with exactly one row per supplied ticket (or per supplied observation when logging). Counts must match the actual tickets and comments.
- If comment, attachment, or transition fails, keep local evidence and report the tool blocker.
