# Smoke Test

## Purpose

This template provides a structured approach for documenting a smoke subset selected from an existing confirmed test inventory.

Its purpose is to identify **which current tests must be run to verify that the critical functions of a build or release operate**, without rewriting the testcase suite.

---

## Canonical Output Format

Smoke artifacts use a **hybrid format**. Build/release context, gaps, assumptions, and execution notes remain section-based. The canonical smoke inventory is maintained as a table of references to existing test IDs.

Smoke recommendations MUST reuse existing `TC-*`, `E2E-*`, `UI-*`, or `API-*` IDs. They MUST NOT create a second executable inventory that duplicates those cases with new expected results.

Do not select a smoke subset by targeting a predetermined percentage or testcase count.

---

## File Name

The canonical smoke artifact is named `Smoke-Test.md`.

When more than one smoke file is kept for the same source, each file carries a version suffix starting at `v1.0`: `Smoke-Test-v1.0.md`, `Smoke-Test-v1.1.md`.

---

## Template Structure

```text
# Smoke Test Scope

## Smoke Summary

## Build / Release Context

## Critical Functions

## Smoke Scope
    → canonical smoke table

## Coverage Gaps

## Excluded Scope

## Entry Criteria

## Exit Criteria

## Assumptions / Open Questions

## Execution Notes
```

---

## Canonical Smoke Table

| Smoke ID | Source Test ID | Source Artifact | Critical Function / Behavior | Selection Rationale | Priority | Traceability | Decision |
|---|---|---|---|---|---|---|---|
| SMK-001 | TC-001 | Test Cases | <critical function stated by the source> | <why this existing case is sufficient> | High / Medium / Low | <REQ / AC / BR / release source> | Include / Exclude / Clarify |

### Column Rules

| Column | Requirement |
|---|---|
| Smoke ID | Stable unique identifier, e.g. `SMK-001`. |
| Source Test ID | Existing executable ID, such as `TC-001` or `E2E-001`. The ID MUST exist in the supplied artifact. |
| Source Artifact | The inventory that owns the ID: Test Cases, E2E Tests, UI Tests, or API Tests. |
| Critical Function / Behavior | The build-critical behavior this row checks. |
| Selection Rationale | Why this existing case is included, excluded, or left for clarification. |
| Priority | Smoke execution priority. |
| Traceability | Requirement, acceptance criterion, rule, release, or smoke-policy reference. |
| Decision | `Include`, `Exclude`, or `Clarify`. |

---

## Writing Guidelines

- Reuse the current testcase suite. Do not renumber or rewrite `TC-*` rows for smoke.
- Trace every Include row to a stated critical function.
- Prefer the smallest existing case that observes the critical outcome.
- Keep clarification-dependent behavior in `Clarify`/open, not as executable smoke content.
- Record a coverage gap when a confirmed critical function has no existing executable case.
- Do not treat Regression Minimum as smoke unless the project explicitly equates them.
- Do not call the full suite smoke merely because a release occurred.
- Distinguish smoke from sanity and from regression.

---

## Expected Output

A completed smoke artifact should:

- make the selected existing IDs easy to execute;
- explain why each ID is included, excluded, or clarification-dependent;
- preserve traceability to critical functions and existing coverage;
- show gaps without inventing expected results;
- support a stop/go decision after the build or release check.

---

## Validation

Before delivery, verify that:

- every selected Source Test ID exists in the supplied artifacts;
- every Include row has a stated critical function;
- no selected ID is fabricated;
- the smoke count equals the number of unique Include IDs;
- clarification-dependent items are not converted into executable expectations;
- scope was not chosen by percentage or target count.

A count mismatch or inclusion of nonexistent coverage IDs is a validation failure and must be corrected before delivery.

---

## Related Templates

- `TestCase.md`
- `E2E-Test.md`
- `UI-Test.md`
- `Regression.md`
