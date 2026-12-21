# `.agent` — Portable QA-AI Pack

Self-contained pack for using QA-AI capabilities in other AI runtimes or projects.

```text
.agent/
├── README.md
├── rules/          ← portable behavioral rules
├── skills/         ← snapshot of canonical skills
├── workflows/      ← snapshot of canonical workflows
└── shared/         ← snapshot of standards/templates/checklists/knowledge needed by skills
```

## Ownership in This Repository

| Location | Role |
|---|---|
| Root `skills/`, `workflows/`, `shared/` | **Canonical source of truth** for local Cursor / Claude Code work |
| Root `CLAUDE.md`, `.cursor/rules/` | Live runtime entrypoints for this repo |
| `.agent/` | Portable snapshot for reuse elsewhere |

Do not edit only `.agent/` and assume root will stay in sync. Change canonical root first, then refresh `.agent/` when you intentionally publish a portable pack.

## How To Use Elsewhere

1. Copy the entire `.agent/` folder into the target project or agent bundle.
2. Point the runtime at `.agent/rules/` first (apply order in `rules/README.md`).
3. Resolve capabilities from `.agent/skills/` and `.agent/workflows/`.
4. Use `.agent/shared/` for templates/standards/checklists/knowledge referenced by those skills.
5. Keep project requirements / tickets as authoritative input above all framework files.

## Ticket Intake

Use `workflows/ticket-intake` (summarized by `rules/ticket-to-tests.md`):

- **Task / Story / Feature** → delegates to `testcase-generation`
- **Bug / Defect** → delegates to `bug-verification` (PASS/FAIL/Blocked branches + comment)
- **New defect to file** → `bug-logging` (draft, review, then one Jira or OpenProject ticket)

For revision-aware regenerate, also apply `rules/incremental-regeneration.md`. For workspace approval/freshness, apply `rules/workspace-lifecycle.md`. For logging bugs or posting verification comments/status changes, apply `rules/bug-ticket-conventions.md`. For XLSX/CSV export, apply `rules/export-conventions.md`.

## Out of Scope

`.agent/` does not replace:

- project `workspace/` artifacts;
- deterministic `scripts/` validators (optional companion from the host repo);
- platform MCP connectors (Jira/OpenProject auth remains runtime-specific).

## Refresh Pack

From repo root (PowerShell):

```powershell
robocopy skills .agent\skills /MIR
robocopy workflows .agent\workflows /MIR
robocopy shared .agent\shared /MIR
```

Re-check `rules/` manually after changing `CLAUDE.md` or `.cursor/rules/`.
