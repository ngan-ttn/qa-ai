Generate end-to-end tests through the canonical QA-AI `e2e-test-generation` workflow.

1. Read `workflows/e2e-test-generation/README.md`.
2. Read `skills/e2e-test-generator/README.md` and `shared/templates/E2E-Test.md`.
3. Require an authoritative actor journey. Do not invent checkout, payment, fulfillment, or other common flows.
4. Reuse existing Requirement Analysis, Business Rules, Scenarios, and Test Cases when they remain valid.
5. Keep generic `TC-*` ownership in `testcase-generator`. E2E rows must add journey-level value.
6. Follow `shared/templates/E2E-Test.md` exactly: the executable `E2E-*` inventory MUST be one canonical Markdown table under `## E2E Tests`.
7. Keep clarification-dependent journeys without an authoritative oracle outside executable `E2E-*` rows.
8. When a requirement and Figma/design both exist, list every journey gap between them.
9. Reconcile all reported e2e counts against actual unique IDs/rows before delivery.
10. Run applicable validators when repository artifacts are written or changed.
