Log a newly observed defect through `workflows/bug-logging`.

1. Read `workflows/bug-logging/README.md`.
2. Capture the observation: environment, module, screen, preconditions, data, steps, actual result, and evidence. Record expected result only when a requirement, rule, AC, test case, or accepted design supplies it.
3. Draft one ticket with `shared/templates/Bug-Report.md`:
   - title `[môi trường][module - screen] - Defect Summary`
   - Reporter: the QC's own tracker account (display name follows the project, for example `Ngan Nguyen` or `Ngân Nguyễn`)
   - Priority `Critical` | `High` | `Medium` | `Low`, with a reason from the observed impact
   - Layer `FE` | `BE` only when it can be determined; otherwise leave it empty and add no Layer label
   - Platform `WEB` | `MB`
   - Labels only when matching labels already exist on the project or tracker
   - On Jira put these in Details, not in the description: Priority field, plus Platform, and Layer when determined, as labels (`--platform`, optional `--layer` of `tools/jira-client`)
   - body: Environment, Preconditions, Steps to Reproduce, Actual Result plus evidence, Expected Result
   - when several QC-approved UI defects from the same screen in one run are logged together: keep Environment and Preconditions, then the `UI Defects` table `STT | Screen | Steps/Actual | Expected`
4. Do not invent missing title segments, layer, platform, or priority. Ask once when platform or priority cannot be judged. When the layer cannot be determined, omit it (no `--layer`, no Layer label) instead of asking.
5. Review it with `skills/bug-report-reviewer` and `shared/checklists/Bug-Report.md`.
6. If review findings block filing, stop at `Blocked` and do not create a ticket.
7. Otherwise choose one tracker, `jira` or `openproject`. Ask once if the user did not choose.
8. Create one Bug/Defect ticket only when the user authorized filing and the tracker tool, credentials, and project are available. Use the template title, fields, and body, and attach image/video/file evidence to Actual Result, or to the matching `Steps/Actual` and `Expected` cells when the UI Defects table is used.
8a. No Atlassian MCP tool available? For Jira use `python tools/jira-client/jira.py create ...` (see `tools/jira-client/README.md`). It is a dry run until `--yes`; add `--yes` only after the user authorized filing. It stops if the project has no `Bug` issue type; ask the user, do not substitute. Images/videos in the body are embedded inline with the markdown image syntax whose target is attachment:<file name> (README: Evidence).
8b. When the Expected Result needs stakeholder confirmation (no requirement defines it), move the created ticket to `Waiting to Confirm` if the tracker offers that status; otherwise report it as pending.
8c. Several observations in one request: follow `Multiple Defects in One Request` in the workflow. One ticket per defect, each reviewed and filed independently, and one summary table with one row per supplied observation, unless step 8d applies.
8d. Several QC-approved UI defects from the same screen in one run: file one ticket. Use the `UI Defects` table `STT | Screen | Steps/Actual | Expected`. Put the supplied screen name in `Screen`. Put full steps, actual result, and image or video evidence in `Steps/Actual`. Put the approved expected result and corresponding evidence in `Expected`.
9. If the tracker is not connected, keep the local draft and return `Draft`.
10. Do **not** invent evidence, expected behavior, root cause, severity, duplicates, custom fields, extra assignees, or new label names.
11. Do **not** use this command to retest an existing bug. Use `/verify-bug` for that. Verification comments keep `STT | Scenario | Evidence | Status`.
