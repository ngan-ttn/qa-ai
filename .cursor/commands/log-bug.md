Log a newly observed defect through `workflows/bug-logging`.

1. Read `workflows/bug-logging/README.md`.
2. Capture the observation: environment, module, screen, preconditions, data, steps, actual result, and evidence. Record expected result only when a requirement, rule, AC, test case, or accepted design supplies it.
3. Draft one ticket with `shared/templates/Bug-Report.md`:
   - title `[môi trường][module - screen] - Defect Summary`
   - Reporter `Ngan Nguyen`
   - Priority `Critical` | `High` | `Medium` | `Low`, with a reason from the observed impact
   - Layer `FE` | `BE`
   - Platform `WEB` | `MB`
   - Labels only when matching labels already exist on the project or tracker
   - body: Environment, Preconditions, Steps to Reproduce, Actual Result plus evidence, Expected Result
4. Do not invent missing title segments, layer, platform, or priority. Ask once when those cannot be judged.
5. Review it with `skills/bug-report-reviewer` and `shared/checklists/Bug-Report.md`.
6. If review findings block filing, stop at `Blocked` and do not create a ticket.
7. Otherwise choose one tracker, `jira` or `openproject`. Ask once if the user did not choose.
8. Create one Bug/Defect ticket only when the user authorized filing and the tracker tool, credentials, and project are available. Use the template title, fields, and body, and attach image/video/file evidence to Actual Result.
9. If the tracker is not connected, keep the local draft and return `Draft`.
10. Do **not** invent evidence, expected behavior, root cause, severity, duplicates, custom fields, extra assignees, or new label names.
11. Do **not** use this command to retest an existing bug. Use `/verify-bug` for that.
