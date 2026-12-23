# `.agent/rules`

Portable behavioral rules for QA-AI agents. These rules are extracted from root `CLAUDE.md`, `.cursor/rules/`, and cross-cutting MUST constraints used by skills/workflows.

## Apply Order

Always:

1. `source-priority.md`
2. `information-classification.md`
3. `source-grounding.md`
4. `assumption-propagation.md`
5. `capability-routing.md`
6. `workflow-selection.md`
7. `canonical-output.md`
8. `artifact-boundaries.md`

Conditional:

9. `coverage-status.md` — producing or reviewing coverage judgments
10. `ticket-to-tests.md` — points to `workflows/ticket-intake` (Task→`testcase-generation`, existing Bug→`bug-verification`, new defect→`bug-logging`)
11. `incremental-regeneration.md` — revision-aware `Regenerate` with a prior canonical baseline
12. `workspace-lifecycle.md` — project/feature workspace, approval, freshness, execution evidence
13. `bug-ticket-conventions.md` — logging a new bug (title, fields, priority/layer/platform/labels) and verification comments (title color, scenario table, evidence per scenario, PASS/FAIL status transition)
14. `export-conventions.md` — exporting scenarios/test cases/coverage/regression to XLSX/CSV (canonical source, columns, allowed Status / Bug Priority / Bug Status values)

## Ownership

- In this repository, root `CLAUDE.md` and `.cursor/rules/` remain the live Cursor/Claude entrypoints.
- `.agent/rules/` is the portable pack for other AI runtimes or other projects.
- Slash-command entrypoints for the same work live in `.agent/commands/`, snapshotted from `.cursor/commands/`.
- When rules change in the live entrypoints, sync this folder deliberately; do not maintain conflicting semantics.
