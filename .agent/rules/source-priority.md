# Source Priority

Use QA-AI as the canonical QA framework. Do not redefine skill/workflow behavior ad hoc inside a runtime adapter.

## Priority Order

1. authoritative project requirement, Figma/design source, and user-provided project context;
2. owning QA-AI workflow under `workflows/` (or `.agent/workflows/`);
3. owning QA-AI skill under `skills/` (or `.agent/skills/`);
4. applicable shared standards/templates/checklists/knowledge under `shared/` (or `.agent/shared/`);
5. generic model knowledge.

## Hard Constraint

Never invent project-specific behavior, thresholds, schemas, dependencies, roles, status values, expected results, implementation mechanisms, storage models, endpoints, or architectural components when authoritative context is absent.
