# Ticket Intake Routing

Use this rule when the user provides a ticket link/key (Jira, OpenProject, or pasted issue).

## Owning Workflow

Read and follow `workflows/ticket-intake/README.md`. Also apply `.agent/rules/bug-ticket-conventions.md` when logging or verifying bugs.

## Branching

1. Fetch/persist/register the ticket source.
2. Detect issue type:
   - **Task / Story / Feature / Improvement** → Path A → `workflows/testcase-generation`
   - **Bug / Defect** → Path B → `workflows/bug-verification`
   - Ambiguous → ask once; do not run both by default.
3. Prefer `/from-ticket` as the router; `/verify-bug` when already verifying a bug; `/log-bug` when filing a newly observed defect; `/from-ticket-generate-tests` for Task Path A only.
4. A title/summary alone is not sufficient oracle material when description / AC / repro steps are missing.
5. Do not invent missing ticket/project behavior or verification evidence.

### Path A — Task / Story / Feature

Delegate to `testcase-generation` (analyze → requirement review gate → BR → SC → TC).
When Figma/design or visual checks are in scope, also run `ui-test-generator`.
When the source states a multi-step actor journey or the project requires end-to-end coverage, also run `e2e-test-generator`.
After requirement analysis and before business rules, run the review gate of `workflows/testcase-generation` Step 1.1. Stop and ask the user when a finding is blocking.
Keep Blocked items out of executable `TC-*` rows.
After test cases exist, and only with user authorization, create one `Create Testcase` subtask under the ticket as described in `workflows/ticket-intake` Step 3A.1.

### Path B — Bug / Defect

Delegate to `bug-verification` (mode `confirm-bug` or `retest-fix`; outcome branches; comment evidence).
For `retest-fix`, move status to PASS or Fail/Re-Open only per the workflow rule. No transition for `confirm-bug` or `Blocked`. Never change resolution, assignee, or priority unless asked.
Do not generate SC/TC unless also requested.

A newly observed defect that still needs a Jira or OpenProject ticket uses `workflows/bug-logging` (`/log-bug`), not Path B.
