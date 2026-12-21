# Assumption Propagation and Expected Results

Applies to scenario design, testcase generation, API tests, SQL validation, regression analysis, coverage review, and any artifact that contains expected behavior.

## Rules

- Unresolved assumptions and unknowns must **not** become authoritative expected results by default. Labeling a behavior as an assumption does not make it valid to assert as an executable expected result.
- Use confirmed requirements, confirmed business rules, and source-supported behavioral implications as the default basis for executable expected results.
- Apply source grounding to the **entire executable testcase**, not only its Expected Result. Preconditions, test data, actions/steps, intermediate assertions, and final assertions must not require an unconfirmed behavior or implementation detail.
- If the source does not define how a state is observed, keep the assertion at the source's abstraction level and record observability as a clarification/execution dependency rather than inventing a signal.
- If a candidate test depends on unresolved behavior, place it under `Clarification-Dependent`, `Blocked`, `Candidate`, `Pending Confirmation`, or equivalent status instead of presenting it as an executable passing test.
- Only generate assumption-based executable tests when the user explicitly authorizes assumption-based design or provides the assumption as accepted project context.
- Do not claim `complete`, `full`, or equivalent coverage when unresolved clarification-dependent behavior remains outside executable coverage.
- A test setup/precondition must follow the same grounding rule as its expected result.
- Dependencies must be source-grounded.
- Before finalizing test artifacts, perform an assumption-propagation check over every testcase field.

## Propagation Model

```text
Confirmed authoritative behavior
        ↓
Grounded executable step + expected result

Unknown / unresolved assumption
        ↓
Analysis or candidate coverage
        ↓
Clarification-dependent / blocked test
        ↓
NOT an authoritative executable assertion
```
