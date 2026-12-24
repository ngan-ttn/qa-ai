Verify a running UI against Figma through the canonical QA-AI `ui-design-verification` workflow.

1. Read `workflows/ui-design-verification/README.md` and `shared/standards/UI-Design-Verification.md`.
2. Load or create `UI-Project-Profile.md`. Require Figma URL, readable Inspect, website URL, viewport, and frame scope. Default to one named frame when scope is not expanded.
3. Execute `skills/ui-design-analyzer` against Figma Inspect and follow `shared/templates/Design-Inventory.md`. Record unread values as Unknown. Do not modify the Figma file. If Figma exists but Inspect cannot be read, stop at Blocked.
4. Reuse a matching `UI-*` inventory when it exists. Run `skills/ui-test-generator` only when no inventory exists and the user authorized test generation. Otherwise verify Confirmed design facts with `UV-*` checks.
5. Execute `skills/ui-design-verifier` against the running UI. Inspect the application for observed values. The local Playwright adapter `tools/playwright-ui` may open the URL, capture the viewport, and dump computed CSS. Keep Figma Inspect or the Design Inventory as the visual oracle. Do not take expected results from the application.
6. Do not invent a default visual tolerance. Treat visual diff as supporting evidence unless the project supplied a tolerance.
7. Follow `shared/templates/UI-Verification-Report.md` exactly: the verification inventory MUST be one canonical Markdown table under `## Verification Results`.
8. Mark a check Blocked when the oracle, environment, designed state, or measurement method is missing. Do not fabricate evidence.
9. Package acceptance evidence only when the project requires it. Do not log defects unless the user asked. If QC asks to log several approved UI defects from the same screen in one run, file one ticket with `STT | Screen | Steps/Actual | Expected`.
10. Reconcile reported counts against actual unique IDs/rows before delivery.
11. Run applicable validators when repository artifacts are written or changed.
