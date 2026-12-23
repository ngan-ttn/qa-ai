Generate test artifacts through the canonical QA-AI testcase-generation workflow.

1. Read `workflows/testcase-generation/README.md`.
2. Resolve each required skill from `skills/` in the workflow-defined order.
3. Preserve upstream artifact contracts and traceability.
4. Use authoritative project requirements as the test oracle. When Figma or another design source is supplied, also use it as the UI oracle for visible flow, copy, states, layout, and stated visual tokens.
5. Do not invent missing project behavior or visual values.
6. Keep generic testcase design technology-neutral unless specialized API/SQL/UI/E2E validation is required. When Figma is supplied or the project requires visual checks such as font size or color, also run `skills/ui-test-generator` and follow `shared/templates/UI-Test.md`.
7. When the source states a multi-step actor journey, or the user/project requires end-to-end coverage, also run `skills/e2e-test-generator` and follow `shared/templates/E2E-Test.md`. Do not invent a journey from isolated rules.
8. When the source states a performance objective, or the user/project requires performance coverage, also run `skills/performance-test-generator` and follow `shared/templates/Performance-Test.md`. Do not invent a threshold.
9. When the source states a security control, or the user/project requires security coverage, also run `skills/security-test-generator` and follow `shared/templates/Security-Test.md`. Do not invent a control or write exploit procedures.
10. When the source states a persistence or data-integrity outcome, or the user/project requires DB/SQL coverage, also run `skills/sql-validation` and follow `shared/templates/SQL-Validation.md`. Do not invent tables or columns.
11. Follow `shared/templates/TestCase.md` exactly: the executable `TC-*` inventory MUST be one canonical Markdown table under `## Test Cases`; do not render section-per-testcase blocks or separate per-testcase steps tables.
12. Keep clarification-dependent/Blocked behavior without an authoritative oracle outside executable testcase rows.
13. Reconcile all reported testcase/scenario/category counts against actual unique IDs/rows before delivery.
14. Run applicable validators when repository artifacts are written or changed.
