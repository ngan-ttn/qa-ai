# Workspace Lifecycle

Applies when using a project/feature workspace (`workspace/projects/...` or an equivalent operational store).

Canonical location:

```text
workspace/projects/<project-id>/features/<feature-id>/
```

`workspace/current/` is only a convenience working area. It is not the authoritative long-term source of truth.

## Artifact Lifecycle

```text
Draft → Review → Approved → Superseded → Archived
```

## Freshness

```text
Current
Stale
Unknown
```

Lifecycle and freshness are separate. An artifact may be `Approved` and `Stale` at the same time.

## Rules

- AI generation or AI self-review does **not** authorize `Approved`.
- Promotion to `Approved` requires explicit operator / reviewer evidence.
- Lifecycle status and freshness are separate dimensions; do not infer approval from `Current` freshness or from successful generation.
- Register sources before treating ticket/requirement files as authoritative workspace inputs.
- Register artifacts with real dependency links (source → analysis → rules → scenarios → cases) after generation.
- Derived exports are not canonical merely because they are easier to execute or import.
- Canonical test-case execution status for export lives in the Markdown `## Execution History` table. Record results with `scripts/export/record_execution.py`; do not type them into the workbook.
- Structured execution runs, when used, live under `executions/RUN-*` and follow `shared/standards/Execution.md`.
- Execution evidence must remain auditable; `Blocked` must not be conflated with `Fail`; retests must not overwrite prior results when execution records exist.
- When a new authoritative source baseline replaces the previous one, snapshot the prior revision before advancing. Do not silently overwrite historical evidence.

If the host project has no workspace tooling, keep artifacts clearly named and traceable, and still do not self-approve.
