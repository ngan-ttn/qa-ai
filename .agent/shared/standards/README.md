# Shared Standards

The `shared/standards/` directory contains the core standards that define how documentation, prompts, knowledge, operational workspaces, artifact exports, test execution evidence, and AI-generated outputs are created and maintained across this repository.

---

## Purpose

These standards exist to:

- keep documentation and prompts consistent;
- keep AI-generated outputs reviewable and maintainable;
- keep knowledge articles structured and quality-gated;
- keep workspace lifecycle and provenance explicit;
- keep export and execution evidence auditable;
- support reusable skills and workflows without redefining local conventions.

---

## Standards

| Document | Description |
|---|---|
| `Metadata.md` | Defines standard metadata, versioning, status, and maintenance information. |
| `Naming.md` | Defines naming conventions for directories, files, documents, prompts, workflows, and related assets. |
| `Documentation.md` | Defines writing and Markdown formatting standards. |
| `Output.md` | Defines quality and formatting standards for AI-generated outputs. |
| `Prompt.md` | Defines principles for reusable and maintainable prompts. |
| `Knowledge-Article.md` | Defines structure, depth, quality gates, ownership, and freeze criteria for knowledge articles. |
| `Workspace.md` | Defines canonical project/feature workspace structure, source/artifact identity, revision preservation, lifecycle, dependency, provenance, and freshness rules. |
| `Export.md` | Defines canonical-source preservation, normalized export models, XLSX/CSV rendering, provenance, freshness, profiles, and export-integrity validation. |
| `Execution.md` | Defines execution runs/results, canonical statuses, lifecycle, provenance, blockers, defect linkage, retest history, current disposition, and summary reconciliation. |
| `Change-Intelligence.md` | Defines change-set, impact, and incremental QA planning contracts for change-driven QA work. |
| `UI-Design-Verification.md` | Defines the canonical Figma Inspect architecture, project adaptation profile, and design-versus-UI comparison rules. |

---

## Usage

Before creating or modifying repository artifacts:

1. identify the applicable standard or standards;
2. review the corresponding document;
3. follow the defined conventions and quality gates;
4. apply the standards consistently throughout the artifact.

Operational project artifacts under `workspace/` must additionally follow `Workspace.md`; lifecycle and freshness are separate dimensions and project artifact approval must not be inferred from AI generation/self-review.

Derived spreadsheet/CSV/import artifacts must follow `Export.md`; exported representations do not become canonical merely because they are easier to execute or import.

Execution records under `workspace/.../executions/` must follow `Execution.md`; result history must remain auditable, `Blocked` must not be conflated with `Fail`, and retest attempts must not overwrite prior results.

UI verification against Figma must follow `UI-Design-Verification.md`. A new project adapts by supplying `shared/templates/UI-Project-Profile.md`. When Figma exists, readable Inspect is the design oracle. Initial setup uses `workflows/ui-design-setup`. Repeatable execution uses `workflows/ui-regression-execution` against an approved `UI-Tests.md` suite and an approved `Design-Baseline.md`. If Inspect cannot be read, the run stops at `Blocked`. Markdown remains the official QA source. JSON is runtime only.

---

## Design Principles

All standards in this directory are based on:

- **Consistency** — apply the same conventions across the repository.
- **Clarity** — keep standards understandable and unambiguous.
- **Reusability** — design rules that apply across domains and workflows.
- **Maintainability** — keep standards easy to evolve intentionally.
- **Scalability** — support repository growth without major restructuring.
- **Traceability** — connect implementation state to the standards that govern it.
- **Quality before status** — do not promote an artifact or component merely because a physical file exists.

---

## Related Directories and Files

These standards are referenced by:

- `shared/templates/`
- `shared/checklists/`
- `shared/prompt-patterns/`
- `shared/knowledge/`
- `shared/glossary/`
- `skills/`
- `workflows/`
- `workspace/`
- `scripts/export/`
- `scripts/execution/`
- `scripts/change_intelligence/`

---

## Maintenance

Standards should be updated only when a repository-wide convention needs to be introduced, refined, or replaced.

Changes must preserve consistency across existing artifacts wherever possible. Changes to workspace lifecycle/provenance semantics require corresponding review of `workspace/`, `shared/schemas/`, and `scripts/workspace/`. Changes to export semantics require corresponding review of `shared/schemas/` and `scripts/export/`. Changes to execution semantics require corresponding review of `shared/schemas/`, `workspace/`, and `scripts/execution/`. Changes to change-intelligence semantics require corresponding review of `shared/schemas/` and `scripts/change_intelligence/`.
