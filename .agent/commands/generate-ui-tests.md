Generate UI tests through the canonical QA-AI `ui-test-generator` skill.

1. Read `skills/ui-test-generator/README.md`.
2. Use Figma Inspect, a Design Inventory, a design specification when Figma is absent, or another supplied UI source as the authoritative UI oracle.
3. When a requirement also exists, keep business-rule expected results grounded in the requirement and record any Figma/requirement conflict.
4. When Figma exists before a detailed requirement, write basic UI tests only for what the design shows.
5. If the project requires visual checks, assert stated values such as font size, color, spacing, and layout. Do not invent unstated tokens or a default tolerance.
6. Follow `shared/templates/UI-Test.md` exactly: the executable `UI-*` inventory MUST be one canonical Markdown table under `## UI Tests`.
7. Keep clarification-dependent visual checks without an authoritative oracle outside executable `UI-*` rows.
8. Reconcile all reported UI test counts against actual unique IDs/rows before delivery.
9. Run applicable validators when repository artifacts are written or changed.
