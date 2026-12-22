Verify or retest a Bug/Defect like normal QC through `workflows/bug-verification`.

1. Read `workflows/bug-verification/README.md`.
2. Fetch the bug ticket and persist/register source when using a workspace.
3. Resolve mode: `confirm-bug` or `retest-fix` (ask once if unclear).
4. Optionally run `skills/bug-report-reviewer` only as a report-quality gate.
5. Prepare the QC plan: system entry, environment/build, account, data, steps, expected, scenarios to execute.
6. Execute hands-on on the real system:
   - open the system;
   - set preconditions;
   - input/prepare data as needed (record exact values used);
   - follow bug steps;
   - compare observed vs expected;
   - capture screenshot and/or video evidence.
7. Give each scenario a status (`PASS`/`FAIL`/`Blocked`). For `retest-fix`: all scenarios `PASS` → ticket `PASS`; any `FAIL` → ticket `FAIL`. For `confirm-bug`: `Reproduced`/`Not reproduced`/`Blocked`.
8. Post a ticket comment titled `[QC verification - Status PASS]` (green), `[QC verification - Status FAIL]` (red), or `[QC verification - Status Blocked]` (yellow), with environment/build, data used (omit when no test data was used), and a scenario table `STT | Scenario | Evidence | Status`. For FAIL, end the comment with one line asking the dev to re-check. Put each scenario's own image/video/file evidence inside that row's Evidence cell (no separate evidence section; one row = one scenario = its own evidence).
8a. No Atlassian MCP tool available? For Jira use `python tools/jira-client/jira.py` (see `tools/jira-client/README.md`): `comment KEY --body-file ... --attach ...`, then `transition KEY --to "<status>"`. Writes are dry runs until `--yes`; add `--yes` only after the user authorized the comment/transition. Embed each scenario image/video in its Evidence cell with the markdown image syntax whose target is attachment:<file name> (README: Evidence).
9. `retest-fix` only: after commenting, move the ticket to the project's PASS status (PASS) or `Fail`/`Re-Open` status (FAIL), using a status the tracker actually offers; if unclear, ask once and do not guess. No transition for `confirm-bug` or `Blocked`, except when the ticket needs stakeholder confirmation (expected behavior not defined by any requirement): then move it to `Waiting to Confirm` after commenting, if the tracker offers that status.
9b. A ticket whose latest QC verification comment already records PASS/FAIL (or stakeholder-confirmation Blocked) with no fix handover after it: do not re-verify; only move it to the matching status if it does not match (see `Status reconciliation` in the workflow) and report it as `Reconciled`.
9a. Several tickets in one request: follow `Multiple Tickets in One Request` in the workflow. Process each ticket independently (own mode, build, evidence, comment, status), one failure does not stop the others, and finish with one summary table with one row per supplied ticket.
10. Do **not** invent evidence or root cause. Do **not** change resolution, assignee, or priority unless the user asks.
