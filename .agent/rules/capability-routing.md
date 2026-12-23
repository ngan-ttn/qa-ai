# Capability Routing

Read the owning `skills/<skill>/README.md` before performing a QA capability. For coordinated multi-artifact work, read the applicable `workflows/<workflow>/README.md` and preserve stage order.

## Skill Map

| Work | Skill |
|---|---|
| Requirement understanding | `requirement-analyzer` |
| Business rule extraction | `business-rule-extractor` |
| Risk analysis | `risk-analyzer` |
| Scenario design | `scenario-generator` |
| Executable test cases | `testcase-generator` |
| Test data | `test-data-generator` |
| Coverage review | `coverage-reviewer` |
| Regression impact | `regression-impact` |
| Bug report review | `bug-report-reviewer` |
| API-specific design | `api-test-generator` |
| SQL/database validation | `sql-validation` |
| UI/Figma/visual test design | `ui-test-generator` |
| End-to-end / actor-journey test design | `e2e-test-generator` |
| Post-release smoke subset selection | `smoke-test` |

## Constraints

- Use requirement, business-rule, and risk artifacts as upstream evidence when required by the selected capability.
- Do not infer implementation behavior from generic testing knowledge.
- Use specialized API/SQL/UI/E2E capabilities for technical or journey design instead of stretching generic testcase design.
- Do not silently convert optional feedback paths into hard dependencies.
- For risk analysis, do not invent probabilities, monetary loss, penalties, or thresholds; if no authoritative scoring model exists, use supported qualitative levels or `Not Rated`.
