Review existing test artifacts through the canonical QA-AI testcase-quality-review workflow.

1. Read `workflows/testcase-quality-review/README.md`.
2. Read `skills/coverage-reviewer/README.md`.
3. Require sufficient authoritative coverage sources; do not judge completeness from test cases alone. When both a requirement and Figma/design are supplied, use both.
4. Assess completeness, consistency, duplication, and traceability without generating replacement tests unless the user separately requests remediation.
5. Preserve unsupported or missing source context as an explicit review limitation.
6. When requirement and Figma differ, list every gap in the review. Do not silently choose one document. QC verifies against both sources.
