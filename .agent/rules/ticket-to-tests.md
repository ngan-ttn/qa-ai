# Ticket Intake Routing

Use this rule when the user provides a ticket link/key (Jira, OpenProject, or pasted issue).

## Owning Workflow

Read and follow `workflows/ticket-intake/README.md`.

## Branching

1. Fetch/persist/register the ticket source.
2. Detect issue type:
   - **Task / Story / Feature / Improvement** → Path A → `workflows/testcase-generation`
   - **Bug / Defect** → Path B → `workflows/bug-verification`
   - Ambiguous → ask once; do not run both by default.
3. A title/summary alone is not sufficient oracle material when description / AC / repro steps are missing.

### Path A — Task / Story / Feature

Delegate to `testcase-generation` (analyze → BR → SC → TC).  
Do not invent missing behavior; keep Blocked items out of executable `TC-*` rows.

### Path B — Bug / Defect

Delegate to `bug-verification` (mode `confirm-bug` or `retest-fix`; outcome branches; comment evidence).  
Prefer `/from-ticket` or `/verify-bug` when already on a bug ticket.

A newly observed defect that still needs a Jira or OpenProject ticket uses `workflows/bug-logging` (`/log-bug`), not Path B.
