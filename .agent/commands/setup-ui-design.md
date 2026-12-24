Prepare an approved UI suite and design baseline through the canonical QA-AI `ui-design-setup` workflow.

1. Read `workflows/ui-design-setup/README.md` and `shared/standards/UI-Design-Verification.md`.
2. Load or create `UI-Project-Profile.md`. Require Figma URL, readable Inspect, website URL, screen ID, viewport, frame scope, and environment.
3. Read Figma through Figma MCP or another Inspect reader. If Figma exists but Inspect cannot be read, stop at Blocked. Do not modify the Figma file.
4. Execute `skills/ui-design-analyzer` and write `Design-Inventory.md` as the design specification. Markdown is the official QA source. JSON may store runtime dumps only. Do not create a second specification format. Do not use website CSS/text as expected design values.
5. Validate the Design Inventory. Generate the `UI-*` suite with `skills/ui-test-generator`. Generate generic scenarios or `TC-*` cases only when a requirement is also supplied.
6. Execute `skills/coverage-reviewer`. Require QC approval. Write `Design-Baseline.md` as `Review`. Do not mark the baseline `Approved`.
7. Save the suite and baseline for later `workflows/ui-regression-execution`. Do not take expected results from the application.
8. Run applicable validators when repository artifacts are written or changed.
