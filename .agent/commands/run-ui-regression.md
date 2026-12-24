Rerun an approved UI suite against an approved design baseline through the canonical QA-AI `ui-regression-execution` workflow.

1. Read `workflows/ui-regression-execution/README.md` and `shared/standards/UI-Design-Verification.md`.
2. Load approved `UI-Tests.md` and `Design-Baseline.md`. Stop at Blocked unless both the suite and the baseline are `Approved`.
3. Validate website URL, viewport, screen ID, and environment from `UI-Project-Profile.md`.
4. Confirm locators with Chrome DevTools MCP or another running-UI inspector when needed, then store the mapping in the overlay. Execute Playwright Test in `tools/playwright-ui`. The runner reads `Test Steps` and performs overlay actions. Playwright MCP is optional and does not replace Playwright Test.
5. Collect DOM, CSS, geometry, screenshots, console errors, and network errors. Keep Figma Inspect or the approved Design Inventory as the design oracle. Keep approved `UI-Tests.md` as the assertion oracle. Do not use website CSS/text or a prior DevTools measurement as the expected value.
6. Compare geometry and CSS with the approved expected results. Use Pixelmatch against the QC-approved baseline screenshot as visual evidence unless the project supplied a visual tolerance or mask.
7. Do not change expected values to make a check pass. Do not invent locators, a default visual tolerance, a mask, or a severity.
8. Write `UI-Verification-Report.md`. Draft defect proposals only for Fail rows with evidence. Require QC approval. Do not log defects unless asked. If QC asks to log several approved UI defects from the same screen in this run, file one ticket with `STT | Screen | Steps/Actual | Expected`.
9. Run applicable validators when repository artifacts are written or changed.
