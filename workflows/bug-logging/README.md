# Bug Logging Workflow

## Purpose

The `bug-logging` workflow defines how QC logs a newly observed defect:

1. record the observed failure, steps, data, expected result, and evidence;
2. draft one bug report from that observation;
3. review the draft for completeness and reproducibility;
4. create one Bug/Defect ticket on Jira or OpenProject when the tracker is available and creation is authorized.

It owns new-defect orchestration, report drafting, the review gate, and tracker creation. It does not invent evidence, invent expected behavior, invent root cause, verify an existing ticket, or change an existing ticket's status.

---

## When To Use

Use this workflow when:

- QC observed a new failure and wants it logged on Jira or OpenProject;
- a failed check during testing needs a new defect ticket;
- a local bug-report draft should be reviewed and then filed.

Do not use this workflow when:

- an existing Bug/Defect must be confirmed or retested (`workflows/bug-verification`);
- the ticket is a Task/Story/Feature needing test design (`workflows/ticket-intake` Path A);
- only report-quality review is requested with no filing intent (`skills/bug-report-reviewer` alone).

A failed retest of an existing bug stays on that ticket through `bug-verification`. Open a new defect with this workflow only when the user asks to log a separate issue.

---

## Input

### Required Input

- An observed failure, or a draft description that includes actual behavior and the steps that produced it.

### Optional Input

- Target tracker: `jira` or `openproject`;
- project/key or OpenProject project identifier;
- environment/build, module, screen, account/role, and test data;
- expected result grounded in a requirement, acceptance criterion, business rule, test case, or accepted design;
- screenshots, video, logs, or other evidence already captured;
- related requirement, scenario, or test-case IDs;
- layer (`FE` / `BE`) and platform (`WEB` / `MB`) when already known;
- existing tracker labels, when the project or tool already defines them;
- authorization to create the tracker ticket and attach evidence;
- existing defect references used to check duplication.

If the tracker tool or credentials are unavailable, continue through the local draft and review, then stop at `Draft`.

---

## Workflow Flow

```text
Observed failure / draft notes
        ↓
Capture observation and evidence
        ↓
Draft one bug report
        ↓
bug-report-reviewer
        ↓
Blocking findings? ── yes ──► Blocked (do not create ticket)
        ↓ no
Tracker available and create authorized?
        ├─ yes ──► create one Jira or OpenProject Bug/Defect + attach evidence ──► Logged
        └─ no  ──► keep local draft ──► Draft
```

---

## Workflow Steps

### Step 1: Capture the Observation

Record only what was observed or supplied:

| Item | Rule |
|---|---|
| Affected function | From the observation |
| Environment / build | From the run or user; leave unknown if absent |
| Module and screen | From the observation or user; do not invent a screen name |
| Preconditions and data | Exact values used; do not invent business-valid data |
| Steps | Ordered steps that produced the failure |
| Actual result | Observable behavior |
| Expected result | Only from a supplied requirement, rule, AC, test case, or accepted design; otherwise mark it as needing confirmation |
| Evidence | Screenshots, video, or files actually captured; if capture failed, say why |

Do not add root cause or affected-user counts that were not supplied.

Then classify the ticket fields required by `shared/templates/Bug-Report.md`:

| Field | Rule |
|---|---|
| Reporter | The QC's own account on the tracker (the account that files the ticket). The display name follows the tracker and project (for example `Ngan Nguyen` or `Ngân Nguyễn`); do not force one spelling |
| Priority | Assign exactly one of `Critical`, `High`, `Medium`, `Low` from the observed impact, and record the reason |
| Layer | `FE` or `BE` only when the failure location can be determined (supplied by the QC or shown by evidence such as network, API, or log output); otherwise leave it empty and add no Layer label |
| Platform | `WEB` or `MB` from the platform actually used |
| Labels | Apply only labels that already exist on the project or tracker; leave empty when none match |

If platform or priority cannot be judged from the observation, ask once. Do not invent those values. If the layer cannot be determined, leave it empty and add no Layer label; do not guess it and do not ask for it.

### Step 2: Check Supplied Duplicate References

If the user or project context supplies existing defect keys, compare the new observation with those references.

- Note a possible duplicate only when a supplied reference describes the same observable failure.
- Do not search-invent a duplicate, and do not declare two defects duplicates without that evidence.
- If a supplied reference is the same issue, stop and recommend updating that ticket instead of creating another one.

### Step 3: Draft the Bug Ticket

Write the ticket using the canonical structure in `shared/templates/Bug-Report.md`. Use the default body for one defect. Use the `UI Defects` table when the UI screen-run rule applies.

#### Title

```text
[môi trường][module - screen] - Defect Summary
```

- `môi trường` is the supplied environment name, for example a build or test environment label.
- `module - screen` is the supplied module and screen.
- `Defect Summary` is the concise observed failure.
- Do not invent environment, module, or screen. If a title segment is missing, ask once or keep the draft `Blocked`/`Draft` rather than filing an incomplete title.

#### Body

```text
## Environment
- Build: ...
- Browser: ...

## Preconditions
- ...

## Steps to Reproduce
1. ...
2. ...
3. ...

## Actual Result
... [observed failure]
Evidence: screenshot / video / file

## Expected Result
... [specific expected behavior from the requirement or test case]
```

When the UI screen-run rule applies, use this body instead:

```text
## Environment
- Build: ...
- Browser: ...

## Preconditions
- ...

## UI Defects
| STT | Screen | Steps/Actual | Expected |
|---|---|---|---|
| 1 | Cart | Steps: ...<br>Actual: ...<br>Evidence: screenshot or video | Expected: ...<br>Evidence: screenshot or video when available |
```

Rules for this body:

- Environment records the supplied build and browser, plus other supplied environment facts when present.
- Preconditions list the setup actually used.
- Steps are the minimum ordered reproduction steps.
- Actual Result describes the observed failure and points to the attached image, video, or file evidence.
- Expected Result states the specific expected behavior from the requirement or test case. Do not write a vague expected result.
- Keep one defect per ticket, except the UI screen-run rule below. Put unconfirmed expectations and missing evidence outside Actual Result.
- Include the ticket fields Reporter, Priority, Layer, Platform, and Labels from this workflow and the canonical template.
- For the UI screen-run rule, keep Environment and Preconditions, then use the `UI Defects` table. Keep each table row on one Markdown line and use `<br>` inside `Steps/Actual` and `Expected` so steps, results, and evidence stay in the same cells.

### Step 4: Review the Draft

Execute `skills/bug-report-reviewer` against the draft. Apply `shared/checklists/Bug-Report.md` as the review criteria.

- Blocking findings stay visible.
- Do not rewrite facts to make the report look stronger.
- Confirm that Priority is one of `Critical`, `High`, `Medium`, `Low` and that the reason matches the observed impact.
- Confirm Reporter is the QC's own tracker account, Layer is `FE` or `BE` when it was determined (otherwise empty, with no Layer label), and Platform is `WEB` or `MB`.
- Do not assign severity unless the user or project definition supplies it.
- If any blocking finding remains, outcome is `Blocked`. Do not create a tracker ticket.

### Step 5: Resolve the Tracker

Choose exactly one target:

- `jira` when the user names Jira;
- `openproject` when the user names OpenProject;
- ask once when both are possible and the user did not choose.

Do not create the same defect on both trackers.

### Step 6: Create the Ticket or Keep the Draft

Create the ticket only when all of these are true:

- review outcome has no blocking finding;
- the user authorized filing;
- the selected tracker tool and credentials are available;
- the target project is known.

File the reviewed ticket with the title and body from Step 3. Set the ticket fields on the tracker's own fields (the Details panel on Jira), not in the description, and do not repeat them in the body: Reporter (the QC's own tracker account; on Jira this is the account that creates the ticket, so the display name follows the project), Priority on the Priority field, and Layer (only when determined) and Platform as labels `FE`/`BE` and `WEB`/`MB` when the tracker has no dedicated Layer/Platform field (Jira project KAN has none). Apply any other label only when it already exists on the tracker. Keep Layer and Platform in the body only when the tracker has no usable field or label for them. Use the project issue type for Bug/Defect when that type is known from the tracker. Do not invent custom fields, workflow statuses, components, or extra assignees.

Attach the image, video, or file evidence to Actual Result, or to the matching `Steps/Actual` and `Expected` cells when the UI Defects table is used, when the tracker accepts it. If attachment fails, keep the local files and record the tool error on the draft.

When the Expected Result is marked as needing stakeholder confirmation (no supplied requirement, rule, AC, test case, or accepted design defines it), move the created ticket to the status `Waiting to Confirm` after creation, using the transition the tracker offers. If the tracker does not offer that status, leave the ticket in its created status, report it as pending, and do not guess another status.

If the tracker, project, or authorization is missing, keep the local report and set outcome `Draft`.

### Step 7: Record the Logging Result

Assign exactly one outcome:

| Outcome | Meaning |
|---|---|
| `Logged` | One tracker ticket was created; key and URL are recorded |
| `Draft` | The ticket draft passed review, or is ready aside from tracker access, but no ticket was created |
| `Blocked` | Observation or review is not sufficient to file |

For `Logged`, return the tracker, issue key, URL, summary, and evidence links. Optionally record the external key with `scripts/execution/link_defect.py` only when an existing execution run and a `BUG-*` id are already in scope. Do not create an execution run just to store the link.

---

## UI Defects From One Screen Run

When QC has approved several UI defects from the same screen in one execution run, and then asks to log them:

- file those approved UI defects together in one ticket;
- keep Environment and Preconditions;
- put the defects in one `UI Defects` table with columns `STT | Screen | Steps/Actual | Expected`;
- write the supplied screen name in `Screen`;
- write complete steps, actual result, and evidence in `Steps/Actual`;
- write the approved expected result and corresponding expected evidence in `Expected` when that evidence exists;
- use a screenshot, or a video when a still cannot show the asserted behavior;
- keep the canonical title format and use a supplied module and screen; the summary describes the approved UI findings on that screen;
- assign one ticket priority from the highest observed impact among the approved rows, with that observed reason;
- keep each table row on one Markdown line and use `<br>` to separate steps, results, and evidence inside a cell;
- attach every evidence file named in the table;
- do not invent missing evidence, expected values, or screen names;
- do not add a rejected or unapproved proposal to the ticket;
- do not split that same screen-run UI set into one ticket per row.

This rule applies only to QC-approved UI defects from one screen and one run. One UI defect from that run still uses the default body. Defects from different screens, or non-UI defects, still use one defect per ticket. Bug verification comments stay on `workflows/bug-verification` and keep the scenario table `STT | Scenario | Evidence | Status`.

## Multiple Defects in One Request

When the user supplies several observations or screenshots in one request:

- keep one defect per ticket, unless the UI Defects From One Screen Run rule applies; do not split one failure into several;
- draft, review, and file each ticket independently; a `Blocked` or `Draft` result for one defect does not stop the others;
- classify Priority, Platform, Layer (only when determined), and the stakeholder-confirmation status for each defect separately;
- name evidence files so each maps to its ticket;
- compare defects with each other for duplication only when the user names the references;
- end with one table, one row per supplied observation: `Observation | Outcome (Logged / Draft / Blocked) | Key | Priority | Labels | Status | Evidence result or blocker`. The row count must equal the number of supplied observations.

---

## Required Skills

| Skill | Purpose |
|---|---|
| `skills/bug-report-reviewer` | Review the draft for completeness, reproducibility, evidence, and actionability before filing |

Ticket creation uses the available Jira or OpenProject tool. It is not a QA-AI skill.

---

## Required Resources

| Resource | Purpose |
|---|---|
| `shared/templates/Bug-Report.md` | Canonical bug-ticket title and body |
| `shared/checklists/Bug-Report.md` | Review criteria |
| `shared/knowledge/qa/Defect-Reporting.md` | Reporting boundaries |
| `shared/knowledge/qa/Defect-Severity-and-Priority.md` | Keep priority as urgency; use the project scale `Critical` / `High` / `Medium` / `Low` |
| `skills/bug-report-reviewer` | Pre-file review gate |
| Tracker tool (Jira or OpenProject) | Create the issue and attach evidence when available |

---

## Output

- Bug ticket draft with the project title `[môi trường][module - screen] - Defect Summary`, ticket fields, and the Step 3 body
- Structured Bug Report Review
- Exactly one outcome: `Logged`, `Draft`, or `Blocked`
- For `Logged`: tracker name, issue key, URL, title, reporter, priority, layer, platform, labels, and evidence attachment result
- For `Draft` or `Blocked`: the missing tracker access or blocking findings

---

## Validation

The workflow is complete when:

- one defect was drafted from supplied observation, or one UI screen-run ticket was drafted from the QC-approved UI defects;
- the ticket title follows `[môi trường][module - screen] - Defect Summary`, or a missing title segment is explicit;
- the ticket body contains Environment, Preconditions, Steps to Reproduce, Actual Result with evidence, and Expected Result, or the UI Defects table when the one-screen UI run rule applies;
- Reporter is the QC's own tracker account;
- Priority is exactly one of `Critical`, `High`, `Medium`, `Low`, with a reason grounded in the observed impact;
- Layer is `FE` or `BE` when determined, otherwise explicitly empty with no Layer label; Platform is `WEB` or `MB`, or the missing classification was asked and left explicit;
- Labels are either existing tracker labels or explicitly empty;
- `bug-report-reviewer` ran, or the reason it could not run is explicit;
- exactly one outcome was recorded;
- `Logged` includes one tracker key and URL, and evidence attachment success or failure is stated;
- `Draft` explains why no ticket was created;
- `Blocked` lists the blocking gaps and confirms no ticket was created;
- no evidence, expected result, root cause, severity, duplicate, custom field, extra assignee, or new label name was invented.
