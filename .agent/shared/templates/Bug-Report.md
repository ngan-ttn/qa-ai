# Bug Report

## Purpose

This template provides the canonical ticket structure for logging a software defect.

Its purpose is to communicate the observed failure clearly enough for another tester or developer to reproduce it, compare actual and expected results, and inspect the attached evidence.

---

## When to Use

Use this template when:

- Reporting a newly discovered defect.
- Logging a bug ticket on Jira or OpenProject.
- Verifying unexpected system behavior.
- Recording regression issues.
- Documenting production defects.
- Tracking issues identified during testing or review.

---

## Template Structure

### Title

```text
[môi trường][module - screen] - Defect Summary
```

### Ticket Fields

```text
Reporter: <the QC's own tracker account>
Priority: Critical | High | Medium | Low
Layer: FE | BE | (empty when it cannot be determined)
Platform: WEB | MB
Labels: [existing project/tool labels when available]
```

### Body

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

### UI Screen Defect Table

Use this body when several QC-approved UI defects come from the same screen in one execution run. Keep Environment and Preconditions. Replace the single Steps / Actual / Expected sections with one table:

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

Each `Screen` cell records the supplied screen name for that row. Each `Steps/Actual` cell records the reproduction steps, the observed result, and the evidence for that row. Each `Expected` cell records the approved expected result and the corresponding expected evidence when it exists. Keep each table row on one Markdown line. Use `<br>` inside a cell to separate steps, results, and evidence. Embed a screenshot or video with the tracker image syntax when the evidence file is attached.

---

## Section Descriptions

| Section | Description |
|----------|-------------|
| Title | `[môi trường][module - screen] - Defect Summary`. Use only supplied environment, module, and screen values. |
| Reporter | The QC's own account on the tracker. The display name follows the tracker and project (for example `Ngan Nguyen` or `Ngân Nguyễn`); do not force one spelling. |
| Priority | One of `Critical`, `High`, `Medium`, or `Low`, assigned from the observed impact. |
| Layer | `FE` when the observed failure is in the client/UI layer; `BE` when the observed failure is in the server, API, or data layer. Leave it empty, with no Layer label, when the failure location cannot be determined from the supplied observation or evidence. |
| Platform | `WEB` when the failure was observed on web; `MB` when the failure was observed on mobile. |
| Labels | Apply only labels that already exist on the project or tracker. Leave empty when no matching label is available. |
| Environment | Record the supplied build and browser. Add other supplied environment facts when they were observed. |
| Preconditions | List the setup actually required before the failure can be reproduced. |
| Steps to Reproduce | List the minimum ordered steps that produced the failure. |
| Actual Result | Describe the observed failure and point to the attached image, video, or file evidence. |
| Expected Result | State the specific expected behavior from the requirement or test case. |
| UI Defects | One table for several QC-approved UI defects from the same screen and the same run. Columns: `STT`, `Screen`, `Steps/Actual`, `Expected`. |

---

## Priority Assignment

Assign exactly one priority from the observed impact. Record a short reason with the chosen value.

| Priority | Use when the observed failure shows |
|----------|--------------------------------------|
| `Critical` | A primary flow cannot continue, data is lost or corrupted, a security exposure is observed, or the system is unavailable. |
| `High` | A major function fails and no reasonable workaround was observed. |
| `Medium` | A function fails, but a reasonable workaround exists or the impact is limited. |
| `Low` | The issue is cosmetic or minor and does not block the flow. |

Do not invent affected-user counts, revenue loss, or production exposure that was not observed or supplied. If the impact cannot be judged from the observation, ask once before filing.

---

## Writing Guidelines

When documenting defects:

- Use the title format `[môi trường][module - screen] - Defect Summary`.
- Do not invent a missing environment, module, screen, layer, or platform.
- Set Reporter to the QC's own tracker account.
- Assign one priority from `Critical`, `High`, `Medium`, `Low` and state the observed reason.
- Classify Layer as `FE` or `BE` only when it can be determined, and Platform as `WEB` or `MB`, from the observed execution. Leave Layer empty otherwise.
- Apply labels only when matching labels already exist on the project or tracker.
- Describe observable behavior rather than assumptions.
- Keep reproduction steps clear, concise, and repeatable.
- Put the failure description and evidence in Actual Result.
- Write Expected Result from the requirement or test case, and make that expected behavior specific.
- When the UI Defects table is used, put complete steps, actual result, and evidence in `Steps/Actual`, and put the approved expected result and corresponding evidence in `Expected`.
- Use objective and professional language.
- Include only information relevant to understanding and reproducing the issue.

---

## Expected Output

A completed bug report should:

- Identify the environment, module, screen, and observed failure in the title.
- Set Reporter to the QC's own tracker account.
- Assign one priority from the project scale.
- Classify the defect as `FE` or `BE`, and as `WEB` or `MB`.
- Record the build and browser used.
- Enable others to reproduce the defect consistently.
- Describe the observed failure and attach image, video, or file evidence.
- State the specific expected result from the requirement or test case.
- When several QC-approved UI defects from the same screen and run share one ticket, present them in the `UI Defects` table with full steps, results, and evidence in `Steps/Actual` and `Expected`.

---

## Best Practices

- Report one defect per bug report, except QC-approved UI defects from the same screen and the same run, which share one ticket and the `UI Defects` table.
- Reproduce the issue before submitting whenever possible.
- Attach evidence that supports the reported behavior.
- Update the report when new findings become available.
- Avoid including implementation assumptions unless they are verified.
- Update the label list later when a project or tracker defines its own labels.

---

## Related Templates

- `Requirement-Analysis.md`
- `Business-Rule.md`
- `Scenario.md`
- `TestCase.md`
- `Regression.md`
