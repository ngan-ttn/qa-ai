Package acceptance evidence through the canonical QA-AI `acceptance-evidence-packaging` workflow.

1. Read `workflows/acceptance-evidence-packaging/README.md`.
2. Read `skills/acceptance-evidence/README.md` and `shared/templates/Acceptance-Evidence.md`.
3. Require an existing confirmed test inventory plus execution results for those cases.
4. Reuse current `TC-*`, `E2E-*`, `UI-*`, and `API-*` IDs. Do not rewrite the testcase suite or invent new expected results.
5. Allow execution grouped by scenario, but keep one evidence row per defined test case.
6. Do not treat smoke scope, a scenario sample, or a failed-case subset as full acceptance coverage.
7. Follow `shared/templates/Acceptance-Evidence.md` exactly: one canonical evidence table with every defined case.
8. Do not fabricate screenshots, videos, or file paths. Record `Missing Execution` or `Missing Evidence` instead.
9. Evidence for a case is a screenshot or a video. Do not require both unless the project explicitly requires both. Use a screenshot when a still can show the asserted result. Use a video when a still cannot show the asserted behavior clearly, such as navigation, search, loading, reload, or rapid/timed interaction.
10. Reconcile defined-case, complete, missing-execution, missing-evidence, and blocked counts with unique IDs before delivery.
11. Run applicable validators when repository artifacts are written or changed.
