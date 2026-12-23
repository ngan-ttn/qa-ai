Generate database/SQL validations through the canonical QA-AI `sql-validation-generation` workflow.

1. Read `workflows/sql-validation-generation/README.md`.
2. Read `skills/sql-validation/README.md` and `shared/templates/SQL-Validation.md`.
3. Require a stated persistence or data-integrity assertion. Do not invent tables, columns, or relationships.
4. Reuse existing Requirement Analysis, Business Rules, Test Cases, and API tests when they remain valid.
5. Keep generic `TC-*` ownership in `testcase-generator`. SQL rows must add a persistence oracle.
6. Follow `shared/templates/SQL-Validation.md` exactly: the executable `SQL-*` inventory MUST be one canonical Markdown table under `## SQL Validations`.
7. Prefer read-only checks. Do not propose destructive SQL as routine validation.
8. Keep clarification-dependent mappings without an authoritative schema outside executable `SQL-*` rows, or use explicit placeholders.
9. Reconcile all reported SQL counts against actual unique IDs/rows before delivery.
10. Run applicable validators when repository artifacts are written or changed.
