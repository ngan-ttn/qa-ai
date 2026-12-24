Rerun an approved UI suite against an approved design baseline through the canonical QA-AI `ui-regression-execution` workflow.

1. Read `workflows/ui-regression-execution/README.md` and `shared/standards/UI-Design-Verification.md`.
2. Load approved `UI-Tests.md` and `Design-Baseline.md`. Stop at Blocked unless the baseline `Approval Status` is `Approved`.
3. Validate website URL, viewport, screen ID, and environment from `UI-Project-Profile.md`.
4. Execute Playwright Test in `tools/playwright-ui`. Playwright MCP is optional for exploration and does not replace Playwright Test.
5. Collect DOM, CSS, geometry, screenshots, console errors, and network errors. Keep Figma Inspect or the approved Design Inventory as the oracle.
6. Compare geometry and CSS with the approved expected results. Keep screenshot comparison as evidence unless the project supplied a visual tolerance.
7. Do not change expected values to make a check pass. Do not invent locators or a default visual tolerance.
8. Write `UI-Verification-Report.md`. Draft defect proposals only for Fail rows with evidence. Require QC approval. Do not log defects unless asked.
9. Run applicable validators when repository artifacts are written or changed.
