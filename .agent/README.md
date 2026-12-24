# `.agent` — Portable QA-AI Pack

Self-contained pack for using QA-AI capabilities in other AI runtimes or projects.

```text
.agent/
├── README.md
├── rules/          ← portable behavioral rules
├── commands/       ← snapshot of Cursor slash commands
├── skills/         ← snapshot of canonical skills
├── workflows/      ← snapshot of canonical workflows
└── shared/         ← snapshot of standards/templates/checklists/knowledge needed by skills
```

## Ownership in This Repository

| Location | Role |
|---|---|
| Root `skills/`, `workflows/`, `shared/` | **Canonical source of truth** for local Cursor / Claude Code work |
| Root `CLAUDE.md`, `.cursor/rules/`, `.cursor/commands/` | Live runtime entrypoints for this repo |
| `.agent/` | Portable snapshot for reuse elsewhere |

Do not edit only `.agent/` and assume root will stay in sync. Change canonical root first, then refresh `.agent/` when you intentionally publish a portable pack.

## How To Use Elsewhere

1. Copy the entire `.agent/` folder into the target project or agent bundle.
2. Point the runtime at `.agent/rules/` first (apply order in `rules/README.md`).
3. Use `.agent/commands/` as the task entrypoints when the runtime supports slash commands or equivalent prompts.
4. Resolve capabilities from `.agent/skills/` and `.agent/workflows/`.
5. Use `.agent/shared/` for templates/standards/checklists/knowledge referenced by those skills.
6. Keep project requirements / tickets as authoritative input above all framework files.

## Ticket Intake

Use `workflows/ticket-intake` (summarized by `rules/ticket-to-tests.md`):

- **Task / Story / Feature** → delegates to `testcase-generation`
- **Bug / Defect** → delegates to `bug-verification` (PASS/FAIL/Blocked branches + comment)
- **New defect to file** → `bug-logging` (draft, review, then one Jira or OpenProject ticket)

For revision-aware regenerate, also apply `rules/incremental-regeneration.md`. For workspace approval/freshness, apply `rules/workspace-lifecycle.md`. For logging bugs or posting verification comments/status changes, apply `rules/bug-ticket-conventions.md`. For XLSX/CSV export, apply `rules/export-conventions.md`. For e2e journeys use `commands/generate-e2e-tests.md`. For UI design setup use `commands/setup-ui-design.md`. For approved UI regression use `commands/run-ui-regression.md`. For running-UI verification against Figma use `commands/verify-ui-design.md`. For post-release smoke subset selection use `commands/select-smoke-tests.md`. For acceptance image/video evidence use `commands/package-acceptance-evidence.md`. For performance tests use `commands/generate-performance-tests.md`. For security tests use `commands/generate-security-tests.md`. For DB/SQL validations use `commands/generate-db-tests.md`.

## Out of Scope

`.agent/` does not replace:

- project `workspace/` artifacts;
- deterministic `scripts/` validators (optional companion from the host repo);
- operational `tools/` such as Jira client, Demo Shop, or the QC dashboard;
- platform MCP connectors (Jira/OpenProject auth remains runtime-specific).

## Refresh Pack

From repo root (PowerShell). `robocopy /MIR` mirrors each snapshot folder. If `/MIR` is blocked, copy with `Copy-Item` after clearing the destination snapshot folders.

```powershell
robocopy skills .agent\skills /MIR
robocopy workflows .agent\workflows /MIR
robocopy shared .agent\shared /MIR
robocopy .cursor\commands .agent\commands /MIR
```

Then re-check `rules/` manually after changing `CLAUDE.md` or `.cursor/rules/`. Keep `commands/` identical to `.cursor/commands/` except for `.agent/commands/README.md`.
