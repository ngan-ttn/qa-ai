Route a ticket link/key through the canonical QA-AI ticket-intake workflow.

1. Read `workflows/ticket-intake/README.md`.
2. Also apply `.agent/rules/ticket-to-tests.md` / `.cursor/rules/qa-ai-ticket-to-tests.mdc` when present.
3. Fetch the ticket via Atlassian MCP / OpenProject tool when available; otherwise ask for pasted content.
4. Detect issue type and run only the matching path:
   - Task / Story / Feature / Improvement → Path A (`workflows/testcase-generation`)
   - Bug / Defect → Path B (`workflows/bug-verification`)
   - Ambiguous → ask once; do not run both by default.
5. Persist/register workspace source when a feature workspace is used.
6. Path A: after requirement analysis and before business rules, run the review gate of `workflows/testcase-generation` Step 1.1 (`shared/checklists/Requirement-Review.md`; compare the ticket with the project requirement source), report the result, and stop to ask the user when a finding is blocking. Preserve grounding, canonical `TC-*` table contract, and validators. After test cases exist, and only with user authorization, create one `Create Testcase` subtask under the ticket (`workflows/ticket-intake` Step 3A.1); skip it when no test cases were generated.
7. Path B: follow `bug-verification` outcome branches; do not invent evidence; for `retest-fix`, move status to PASS or Fail/Re-Open only per the workflow rule (no transition for `confirm-bug`/`Blocked`; never change resolution/assignee/priority unless asked); do not generate SC/TC unless also requested.
8. Collect missing inputs if needed: ticket URL/key, project-id/feature-id, type confirmation, verification mode, comment-posting authorization.
