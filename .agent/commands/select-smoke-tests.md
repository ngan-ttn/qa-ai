Select a smoke subset through the canonical QA-AI `smoke-test-selection` workflow.

1. Read `workflows/smoke-test-selection/README.md`.
2. Read `skills/smoke-test/README.md` and `shared/templates/Smoke-Test.md`.
3. Require an existing confirmed test inventory plus authoritative critical-function or smoke-policy context.
4. Reuse current `TC-*`, `E2E-*`, `UI-*`, and `API-*` IDs. Do not rewrite the testcase suite or invent new expected results.
5. Do not treat Regression Minimum or the full suite as smoke unless the project explicitly equates them.
6. Do not select smoke scope by percentage or target count.
7. Follow `shared/templates/Smoke-Test.md` exactly: one canonical smoke table referencing existing IDs.
8. Keep clarification-dependent behavior and missing critical-function cases out of executable smoke membership; record gaps instead of inventing oracles.
9. Reconcile the reported smoke count with unique Include IDs before delivery.
10. Run applicable validators when repository artifacts are written or changed.
