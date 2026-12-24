# `.agent/commands`

Portable copies of the Cursor slash commands in `.cursor/commands/`.

In this repository, `.cursor/commands/` remains the live Cursor entrypoint. `.agent/commands/` is the snapshot for other runtimes or other projects.

Each command routes to a canonical workflow or skill. It does not redefine QA semantics.

| Command file | Routes to |
|---|---|
| `from-ticket.md` | `workflows/ticket-intake` |
| `from-ticket-generate-tests.md` | Task Path A → `workflows/testcase-generation` |
| `generate-testcases.md` | `workflows/testcase-generation` |
| `analyze-requirement.md` | `requirement-analyzer` / related understanding skills |
| `generate-ui-tests.md` | `ui-test-generator` |
| `setup-ui-design.md` | `workflows/ui-design-setup` |
| `run-ui-regression.md` | `workflows/ui-regression-execution` |
| `verify-ui-design.md` | `workflows/ui-design-verification` |
| `generate-e2e-tests.md` | `workflows/e2e-test-generation` |
| `review-testcases.md` | `workflows/testcase-quality-review` |
| `analyze-regression.md` | `workflows/regression-analysis` |
| `select-smoke-tests.md` | `workflows/smoke-test-selection` |
| `package-acceptance-evidence.md` | `workflows/acceptance-evidence-packaging` |
| `generate-performance-tests.md` | `workflows/performance-test-generation` |
| `generate-security-tests.md` | `workflows/security-test-generation` |
| `generate-db-tests.md` | `workflows/sql-validation-generation` |
| `verify-bug.md` | `workflows/bug-verification` |
| `log-bug.md` | `workflows/bug-logging` |

When this pack is copied into another project, resolve `workflows/`, `skills/`, and `shared/` against `.agent/`. `scripts/` and `tools/` stay optional companions from the host QA-AI repo.
