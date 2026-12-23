Ingest a **Task / Story / Feature** ticket then generate QA analysis and tests through the canonical QA-AI testcase-generation workflow.

## Goal

Task-type ticket (Jira / OpenProject / pasted issue) → workspace source → analyze → business rules → scenarios → test cases.

For mixed routing by ticket type (Task vs Bug), prefer `/from-ticket` → `workflows/ticket-intake`.

Do **not** use this command for Bug verification (use `/from-ticket` Path B). Do **not** use `workflows/regression-analysis` unless the user explicitly asks for regression impact on an existing suite.

## Steps

1. Identify the ticket source:
   - Jira via Atlassian MCP when available; or
   - OpenProject via the configured tool/export; or
   - user-pasted ticket content when no tool is connected.
2. If Atlassian/OpenProject tools are unavailable, stop the tool-ingest portion, say so, and continue only from pasted/authoritative content the user provides.
3. Initialize or reuse a feature workspace under `workspace/projects/<project-id>/features/<feature-id>/` with `scripts/workspace/init_workspace.py` when needed.
4. Persist the ticket body as a source file under `source/requirements/` (or `source/supporting/` if not authoritative alone) and register it with `scripts/workspace/register_source.py`.
5. Read `workflows/testcase-generation/README.md` and execute skills in order:
   - `skills/requirement-analyzer`
   - review gate (`workflows/testcase-generation` Step 1.1, `shared/checklists/Requirement-Review.md`): report the review result and the differences between the ticket and other sources; stop and ask the user when a finding is blocking
   - `skills/business-rule-extractor`
   - `skills/scenario-generator`
   - `skills/testcase-generator`
   - `skills/ui-test-generator` when Figma/design or visual checks are in scope
   - `skills/e2e-test-generator` when the source states a multi-step actor journey or the project requires end-to-end coverage
   - `skills/performance-test-generator` when the source states a performance objective or the project requires performance coverage
   - `skills/security-test-generator` when the source states a security control or the project requires security coverage
   - `skills/sql-validation` when the source states a persistence or data-integrity outcome or the project requires DB/SQL coverage
6. Write canonical artifacts under `artifacts/`:
   - `Requirement-Analysis.md`
   - `Business-Rules.md`
   - `Test-Scenarios.md`
   - the test case file named after the FRS (`shared/templates/TestCase.md`, File Name)
   - `E2E-Tests.md` when journey coverage is in scope (`shared/templates/E2E-Test.md`)
   - `Performance-Tests.md` when performance coverage is in scope (`shared/templates/Performance-Test.md`)
   - `Security-Tests.md` when security coverage is in scope (`shared/templates/Security-Test.md`)
   - `SQL-Validations.md` when DB/SQL coverage is in scope (`shared/templates/SQL-Validation.md`)
7. Register generated artifacts with `scripts/workspace/register_artifact.py` and preserve dependency links (source → analysis → rules → scenarios → cases).
8. Treat the registered ticket/source as the oracle. Do not invent missing project behavior, thresholds, UI copy, APIs, or post-conditions.
9. Keep clarification-dependent / Blocked behavior outside executable `TC-*` rows.
10. Follow `shared/templates/TestCase.md`: one canonical Markdown table under `## Test Cases`; no section-per-testcase blocks.
11. Reconcile all reported ID/count totals with actual unique rows before delivery.
12. Run applicable validators (`validate_workspace`, `validate_outputs`, `validate_markdown_tables`) when artifacts are written.
13. Optional, only with user authorization: create one `Create Testcase` subtask under the ticket as described in `workflows/ticket-intake` Step 3A.1. Do it after the test cases exist; skip it when none were generated.

## User inputs to collect if missing

- project-id / feature-id (or confirm creating them)
- ticket key/URL, or pasted ticket text
- whether the ticket alone is authoritative, or supporting docs also apply
