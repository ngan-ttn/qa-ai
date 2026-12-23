# Workflow Selection

| Goal | Workflow |
|---|---|
| Ticket link/key → route by type | `workflows/ticket-intake` |
| Bug confirm/retest → PASS/FAIL/Blocked branches + comment | `workflows/bug-verification` |
| New observed defect → draft, review, file on Jira or OpenProject | `workflows/bug-logging` |
| Requirement already local → analyze → scenarios → test cases | `workflows/testcase-generation` |
| Existing scenarios/test cases → completeness / consistency / traceability review | `workflows/testcase-quality-review` |
| Authoritative change + baseline → regression scope tiers | `workflows/regression-analysis` |
| Authoritative actor journey → executable end-to-end tests | `workflows/e2e-test-generation` |
| Post-release / post-build smoke subset from the existing confirmed inventory | `workflows/smoke-test-selection` |
| Image/video evidence pack for executed defined test cases | `workflows/acceptance-evidence-packaging` |
| Authoritative performance objective → executable performance tests | `workflows/performance-test-generation` |
| Authoritative security control → executable security tests | `workflows/security-test-generation` |
| Authoritative persistence outcome → executable SQL validations | `workflows/sql-validation-generation` |

## Boundaries

- `ticket-intake` owns intake and type routing only. Path A delegates to `testcase-generation`; Path B delegates to `bug-verification`.
- `bug-verification` owns verification mode, per-scenario status, outcome branching, the evidence comment, and the `retest-fix` PASS/FAIL status transition (see `bug-ticket-conventions.md`). It does not change resolution, assignee, or priority unless the user asks, and it does not transition status for `confirm-bug` or `Blocked`.
- `bug-logging` owns drafting, reviewing, and filing a new defect. It does not verify an existing ticket or invent evidence, expected results, severity, or tracker fields.
- `testcase-generation` does not own coverage review, regression impact, or execution.
- `testcase-quality-review` does not generate or modify tests; it produces coverage findings only.
- `regression-analysis` does not generate tests, execute regression, or approve releases.
- `e2e-test-generation` owns actor-journey / end-to-end test design. It does not invent journeys, replace generic `TC-*` ownership, or execute tests.
- `smoke-test-selection` selects a smoke subset from existing `TC-*`, `E2E-*`, `UI-*`, and `API-*` IDs. It does not rewrite the testcase suite, invent new smoke expected results, execute smoke, or approve a release.
- `performance-test-generation` owns performance-test design from a stated objective. It does not invent thresholds or execute load tests.
- `security-test-generation` owns security-test design from a stated control. It does not invent controls, write exploit procedures, or execute unauthorized testing.
- `sql-validation-generation` owns DB/SQL validation design from a stated persistence outcome. It does not invent schema, execute SQL, or mutate data.
- `acceptance-evidence-packaging` packages image/video evidence for executed defined test cases. A case needs a screenshot or a video; use video when a still cannot show the asserted behavior clearly. Execution may be grouped by scenario, but every defined case must still appear. It does not rewrite the testcase suite, fabricate evidence, or approve acceptance.
- Change Intelligence (when used) plans incremental QA actions (`Reuse` / `Review` / `Regenerate` / `Revalidate` / `Re-execute` / `Blocked`). It does not replace `regression-impact`, does not generate artifacts, and does not approve or execute tests.
- Preserve workflow stage order. Downstream stages consume validated upstream artifacts rather than reinterpreting the raw source independently.
- Valid existing upstream artifacts should be reused instead of regenerated when they remain applicable.
- If regression scope cannot establish an authoritative change delta or sufficient baseline, stop short of a confirmed regression conclusion and surface the gap.
