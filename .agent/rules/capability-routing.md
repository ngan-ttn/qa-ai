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
| Performance test design | `performance-test-generator` |
| Security test design | `security-test-generator` |
| Post-release smoke subset selection | `smoke-test` |
| Acceptance evidence packaging | `acceptance-evidence` |

## Constraints

- Use requirement, business-rule, risk, and Figma/design artifacts as upstream evidence when required by the selected capability.
- Do not infer implementation behavior from generic testing knowledge.
- Figma is an authoritative UI source for visible flow, copy, states, layout, and stated visual tokens such as font size and color. Figma does not by itself confirm backend rules, thresholds, persistence, or other non-visual mechanisms.
- Use specialized API/SQL/UI/E2E/performance/security capabilities for technical, journey, performance, or security design instead of stretching generic testcase design.
- Use `smoke-test` to select a post-release smoke subset from the existing inventory rather than rewriting the testcase suite.
- Use `acceptance-evidence` to package image/video evidence of executed defined test cases. A case needs a screenshot or a video. Scenario grouping is allowed; every defined case must still appear.
- Do not silently convert optional feedback paths into hard dependencies.
- For risk analysis, do not invent probabilities, monetary loss, penalties, or thresholds; if no authoritative scoring model exists, use supported qualitative levels or `Not Rated`.
