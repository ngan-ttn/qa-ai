# Artifact Boundaries

- Preserve scope and ownership boundaries between skills and workflows.
- Distinguish confirmed, derived, assumed, potential, and unknown information using `information-classification.md`.
- Preserve traceability from artifact statements back to authoritative sources.
- Do not duplicate generic and specialized technical capability logic.
- Skills own capability logic; workflows own sequencing and artifact dependencies; shared resources own templates/standards/checklists/knowledge.
- Runtime adapters / entrypoints may route and present work; they must not redefine canonical QA semantics.
- Load only the owning skill/workflow and the shared/knowledge files needed for the current task; do not read the entire pack by default.
- When repository tooling is available, run applicable deterministic validators under `scripts/` after artifact changes.
- Review changes before commit; do not modify frozen canonical semantics without explicit scope.
- Before delivery, validate mandatory template representation and reconcile reported aggregate counts with actual canonical IDs/rows.
- For operational workspaces, also apply `workspace-lifecycle.md`.
- For revision-aware regenerate work, also apply `incremental-regeneration.md`.
