# Workspace Lifecycle

Applies when using a project/feature workspace (`workspace/projects/...` or an equivalent operational store).

## Artifact Lifecycle

```text
Draft → Review → Approved → Superseded → Archived
```

## Rules

- AI generation or AI self-review does **not** authorize `Approved`.
- Promotion to `Approved` requires explicit operator / reviewer evidence.
- Lifecycle status and freshness are separate dimensions; do not infer approval from `Current` freshness or from successful generation.
- Register sources before treating ticket/requirement files as authoritative workspace inputs.
- Register artifacts with real dependency links (source → analysis → rules → scenarios → cases) after generation.
- Derived exports are not canonical merely because they are easier to execute or import.
- Execution evidence must remain auditable; `Blocked` must not be conflated with `Fail`; retests must not overwrite prior results when execution records exist.

If the host project has no workspace tooling, keep artifacts clearly named and traceable, and still do not self-approve.
