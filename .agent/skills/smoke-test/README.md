# Smoke Test

## Purpose

The `smoke-test` skill selects a post-release or post-build smoke subset from the existing confirmed test inventory.

It owns critical-function identification, smoke-scope selection, and reuse of existing `TC-*`, `E2E-*`, `UI-*`, and `API-*` IDs. It does not rewrite the current testcase suite, invent a second smoke inventory of new expected results, execute tests, or replace regression-impact analysis.

Smoke testing verifies that the most critical functions of a build operate correctly. That question is different from regression, which asks whether a change broke related behavior.

---

## Capability

```text
Release / Build Context + Existing Confirmed Coverage
        ↓
Establish Smoke Objective and Source Authority
        ↓
Identify Critical Functions the Build Must Still Perform
        ↓
Map Those Functions to Existing Test IDs
        ↓
Select the Smallest Defensible Smoke Subset
        ↓
Record Gaps Where a Critical Function Has No Executable Case
        ↓
Structured Smoke Test Scope
```

The current testcase suite remains the source of truth. Smoke scope is a referenced subset of that suite.

---

## When To Use

Use this skill when:

- a project requires smoke testing after a release, deploy, or new build;
- an existing `TC-*` / `E2E-*` / `UI-*` / `API-*` suite must be reduced to a critical-function check;
- QA needs a traceable smoke subset without regenerating test cases;
- a failed smoke result must stop broader testing.

Do not use this skill to generate a full functional suite, analyze change impact, or execute the selected cases.

---

## Input

### Required Input

At least:

- an existing confirmed executable inventory, such as `TC-*` cases, and any in-scope `E2E-*`, `UI-*`, or `API-*` artifacts; and
- sufficient authoritative context to identify the critical functions of the build or release.

Critical-function context may come from requirements, acceptance criteria, a stated smoke policy, release scope, or another project source. Generic "happy path" knowledge is not enough to invent which functions are critical.

### Optional Input

- Structured Requirement Analysis;
- Structured Business Rule Model;
- Structured Risk Analysis;
- Structured Coverage Assessment;
- Structured E2E Test Model;
- Structured UI Test Model;
- Structured API Test Model;
- release notes or build identifier;
- historical smoke or production-escape evidence.

Existing coverage is the selection pool. It is not a substitute for identifying which functions are critical.

---

## Processing

### Step 1 — Establish Smoke Objective and Source Authority

Identify the build or release under check, the smoke trigger, and the authoritative source for critical functions.

Classify:

- requirements and stated project smoke policy are authoritative for which functions must work;
- existing test artifacts are authoritative for reusable IDs, steps, and expected results;
- Regression Minimum is not automatically the smoke subset, because it is change-driven.

If the project does not state critical functions or a smoke policy, record that smoke scope cannot be confirmed. Do not invent a critical-function list from common product practice.

### Step 2 — Identify Critical Functions

List only functions the source supports as necessary for the build to be usable, for example:

- a stated main actor outcome;
- a release-critical rule or acceptance criterion;
- a stated critical journey;
- a stated login, access, or availability check.

Keep each critical function at the source's abstraction level. Do not add unstated integrations, environments, or postconditions.

### Step 3 — Map Existing Coverage

For each critical function, find existing executable IDs that already verify it.

- Reuse the current case. Do not copy its steps into a new smoke case unless the project explicitly requires a separate smoke artifact that still references the original ID.
- Prefer the smallest existing case that observes the critical outcome.
- Include an `E2E-*` case only when the critical function is the stated journey outcome.
- Include `UI-*` or `API-*` only when the critical function is that specialized check.

Every selected ID MUST exist in the supplied artifacts.

### Step 4 — Select the Smoke Subset

Choose the smallest defensible set that can detect whether the critical functions of the build operate.

- Do not select by a target percentage or testcase count.
- Do not include depth, display, or secondary partition cases unless the source makes them critical.
- Do not treat the full suite as smoke merely because a release occurred.
- Clarification-dependent behavior without an authoritative oracle stays `Clarify` and is not executable smoke content.

If the critical-function evidence requires a broad subset, explain that evidence.

### Step 5 — Record Coverage Gaps

If a confirmed critical function has no executable case, record a `Gap` and route remediation to the owning test-design skill. Do not invent a smoke expected result to fill the gap.

Blocked or clarification-dependent items remain outside executable smoke membership.

### Step 6 — Produce Structured Smoke Test Scope

Organize the selected IDs, rationale, gaps, exclusions, and build context in the canonical rendering defined below.

---

## Output

The canonical rendering follows `shared/templates/Smoke-Test.md` and uses a **hybrid document with a table-oriented Smoke Scope section**.

The smoke inventory should use these canonical columns:

| Smoke ID | Source Test ID | Source Artifact | Critical Function / Behavior | Selection Rationale | Priority | Traceability | Decision |
|---|---|---|---|---|---|---|---|

Supporting build/release context, excluded scope, gaps, entry/exit criteria, assumptions, and execution notes remain section-based.

The smoke output must make clear:

- which build or release the subset is for;
- which critical functions the source actually states;
- which existing IDs are reused;
- why each selected ID is in smoke scope;
- which critical functions have no executable case;
- that the current testcase suite was not rewritten;
- uncertainty without inventing critical functions or expected results.

---

## Markdown Table Integrity Gate

Before delivery, validate the entire artifact against the canonical representation rules:

- The Smoke Scope section MUST contain exactly one canonical smoke inventory table.
- The header row, separator row, and every data row MUST contain the same number of cells.
- The smoke table MUST have exactly the 8 canonical columns in the order shown above.
- Every column boundary MUST be represented by a pipe character.
- Supporting tables MUST also have valid, matching cell counts.
- Correct all malformed tables before delivery.

## Dependencies

| Resource | Purpose |
|---|---|
| `shared/standards/` | Output and documentation conventions |
| `shared/templates/Smoke-Test.md` | Smoke scope structure and canonical rendering |
| `shared/checklists/Smoke-Test-Review.md` | Smoke quality controls |
| `shared/knowledge/qa/` | Smoke, regression, and planning context |
| `shared/glossary/QA-Terms.md` | Smoke versus sanity versus regression |

Project smoke policy and requirement evidence override generic knowledge.

---

## Consumers

The output supports:

- post-release or post-build smoke execution decisions;
- `coverage-reviewer` when a critical function has no executable case;
- `testcase-generator`, `e2e-test-generator`, `ui-test-generator`, or `api-test-generator` only when a confirmed critical-function gap requires new coverage;
- `workflows/smoke-test-selection`;
- future deterministic reporting/export tooling.

These are optional feedback paths, not a mandatory circular pipeline.

---

## Limitations

This skill does not:

- rewrite or renumber the current testcase suite;
- generate a parallel set of new smoke cases with new expected results;
- invent critical functions or a project smoke policy;
- select smoke scope by percentage or fixed count;
- treat Regression Minimum as smoke by default;
- execute smoke tests or create an execution schedule;
- determine release approval.

---

## Validation

Validate that:

- every selected Source Test ID exists in the supplied artifacts;
- every Include row traces to a stated critical function;
- the current suite was reused rather than duplicated;
- gaps are explicit where a critical function has no executable case;
- clarification-dependent behavior is not executable smoke content;
- scope was not chosen by percentage or target count;
- reported smoke counts reconcile exactly with unique selected IDs;
- the canonical smoke table remains scanable;
- the output is actionable without regenerating the testcase suite.
