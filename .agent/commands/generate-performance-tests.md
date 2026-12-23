Generate performance tests through the canonical QA-AI `performance-test-generation` workflow.

1. Read `workflows/performance-test-generation/README.md`.
2. Read `skills/performance-test-generator/README.md` and `shared/templates/Performance-Test.md`.
3. Require an authoritative performance objective. Do not invent latency, throughput, concurrency, or duration targets.
4. Reuse existing Requirement Analysis, Business Rules, and Test Cases when they remain valid.
5. Keep generic `TC-*` ownership in `testcase-generator`. Performance rows must add a performance oracle.
6. Follow `shared/templates/Performance-Test.md` exactly: the executable `PERF-*` inventory MUST be one canonical Markdown table under `## Performance Tests`.
7. Keep clarification-dependent objectives without an authoritative oracle outside executable `PERF-*` rows.
8. Reconcile all reported performance counts against actual unique IDs/rows before delivery.
9. Run applicable validators when repository artifacts are written or changed.
