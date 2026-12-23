# E2E Test Generator

## Purpose

The `e2e-test-generator` skill transforms authoritative actor journeys into structured end-to-end test coverage.

It owns journey-level verification across multiple confirmed steps, screens, features, or systems. Generic feature-level scenario and testcase ownership remains in `scenario-generator` and `testcase-generator`. UI visual checks remain in `ui-test-generator`. API contract expansion remains in `api-test-generator`. Database verification remains in `sql-validation`.

Real projects need this capability in addition to atomic functional cases. An executable `TC-*` suite can cover isolated rules and still leave the actor goal unverified.

---

## Capability

```text
Authoritative Journey / Requirement / Existing Coverage
        ↓
Establish E2E Scope and Source Authority
        ↓
Identify Confirmed Actor Journeys
        ↓
Map Main, Alternate, and Exception Paths
        ↓
Attach Observable Journey Outcomes
        ↓
Keep Unspecified Integrations Out of Executable Rows
        ↓
Structured E2E Test Model
```

The skill produces executable journey tests. It does not become a second generic testcase generator, a UI visual suite, or an automation implementation.

---

## When To Use

Use this skill when:

- a real project needs end-to-end coverage in addition to feature-level `TC-*` cases;
- a requirement, story, acceptance criterion, use case, or process description states a multi-step actor goal;
- a journey crosses screens, features, roles, or systems that the source actually describes;
- existing generic cases cover isolated rules, and the actor outcome still needs verification;
- the user or project asks for e2e / end-to-end tests.

Do not use this skill to replace generic functional testcase generation, UI visual checks, API contract design, or SQL validation.

---

## Input

### Required Input

At least one authoritative source that can establish a journey, such as:

- a requirement, story, acceptance criteria, or process description that states an actor goal and the steps to reach it;
- Structured Requirement Analysis or Business Rule Model that preserves those journey steps;
- a user-provided project context that identifies the in-scope journey.

A single isolated rule with no stated journey is not enough to invent an end-to-end flow.

### Optional Input

- Structured Test Scenario Model;
- Structured Test Case Model;
- Structured UI Test Model;
- Structured API Test Model;
- Structured Risk Analysis;
- Figma or another design source for visible screens and navigation that the journey uses;
- existing E2E tests for reuse and duplication checks;
- known integrations, roles, or handoffs stated by the project.

Existing `TC-*` / `UI-*` / `API-*` coverage is supporting evidence. It is not a substitute for an authoritative journey.

---

## Processing

### Step 1 — Establish E2E Scope and Source Authority

Identify the actor, goal, in-scope journey, and authoritative source.

Classify source authority:

- a requirement remains authoritative for business rules, outcomes, roles, and stated integrations;
- Figma/design is authoritative for visible screens, copy, and designed navigation when a design source is supplied;
- existing feature cases may show which steps are already covered atomically, but they do not create a journey the source does not state.

If the source does not state a multi-step actor goal, record that e2e scope cannot be established. Do not invent checkout, payment, fulfillment, or other common journeys.

### Step 2 — Identify Confirmed Actor Journeys

For each in-scope actor goal, identify only journeys the source supports:

- actor and goal;
- preconditions;
- ordered steps that cross more than one confirmed behavior, screen, feature, or system;
- main success outcome;
- stated alternate or exception branches;
- postconditions the source actually defines.

Keep one primary journey objective per candidate. Do not merge unrelated features merely because they exist in the same product.

### Step 3 — Map Main, Alternate, and Exception Paths

Create journey coverage for:

- the main success path;
- stated alternate paths that still reach a meaningful outcome;
- stated exception paths, interruptions, or recovery;
- permission or role variants when the source defines them.

Use use-case reasoning from `shared/knowledge/testing-techniques/Specification-Based/Use-Case-Testing.md` when applicable. Techniques do not justify inventing missing steps, systems, or postconditions.

### Step 4 — Separate Journey Coverage from Atomic Coverage

Generic `TC-*` cases remain owned by `testcase-generator`.

This skill adds e2e-specific value:

- the actor goal is verified across the stated journey, not only at one isolated rule;
- handoffs between confirmed steps, screens, or systems are observed;
- the final business outcome is asserted at the source's abstraction level.

Do not duplicate an atomic `TC-*` case unless the e2e test adds journey-level value. Reference existing `SC-*` / `TC-*` / `UI-*` / `API-*` IDs when they support a journey step.

### Step 5 — Define Observable Journey Assertions

Specify checks a tester can observe:

- visible state, message, destination, or business result at the end of the journey;
- intermediate outcomes only when the source defines them as required checkpoints;
- data or integration results only when an authoritative oracle states them.

If the source does not define how a downstream system, persistence store, or notification is observed, keep the assertion at the source's abstraction level and record observability as an execution dependency. Do not invent APIs, tables, selectors, or services.

### Step 6 — Keep Unspecified Integrations Out of Executable Rows

Clarification-dependent journeys, missing handoffs, unstated systems, and unknown postconditions stay outside executable `E2E-*` rows.

When Figma and a requirement both exist, record every journey/design gap. Do not silently choose one source.

### Step 7 — Produce Structured E2E Test Model

Organize stable IDs, journey, actor, systems/screens, preconditions, steps, data, expected result, priority, and traceability in the canonical rendering defined below.

---

## Output

The canonical rendering follows `shared/templates/E2E-Test.md` and uses a **hybrid + table-oriented document**.

### Mandatory Canonical Representation

The complete executable e2e inventory MUST be rendered as **one canonical Markdown table under `## E2E Tests`**.

- Each executable `E2E-*` MUST occupy one row.
- Do NOT render `### E2E-*` or other section-per-test blocks.
- Do NOT create a separate step table for each e2e test.
- Ordered steps MUST remain inside the `Test Steps` cell using numbered text separated by `<br>`.
- Clarification-dependent journeys without an authoritative oracle MUST remain outside the executable `E2E-*` inventory.

The executable inventory uses these canonical columns:

| E2E Test ID | Journey / Flow | Actor | Systems / Screens | Preconditions / Setup | Test Steps | Test Data | Expected Result | Priority | Traceability |
|---|---|---|---|---|---|---|---|---|---|

The e2e table must preserve:

- stable E2E Test ID;
- journey and actor;
- systems or screens the source places in the journey;
- case-specific preconditions/setup;
- ordered executable steps;
- test-data references or logical data needs;
- observable journey outcome grounded in the authoritative source;
- priority;
- traceability to requirements, rules, scenarios, and supporting atomic cases where those IDs exist;
- uncertainty without inventing expected behavior.

---

## Markdown Table Integrity Gate

Before delivery, validate the entire artifact against the canonical representation rules:

- The E2E Tests section MUST contain exactly one canonical executable e2e inventory table.
- The header row, separator row, and every data row MUST contain the same number of cells.
- The e2e table MUST have exactly the 10 canonical columns in the order shown above.
- Every column boundary MUST be represented by a pipe character; never concatenate adjacent column labels into one header cell.
- Ordered steps may use HTML line breaks inside a cell, but MUST NOT create nested tables or additional e2e rows.
- Supporting inventory tables MUST also have valid, matching cell counts across header, separator, and data rows.
- Correct all malformed tables before delivery. An artifact that fails this gate is not canonical-format compliant even if its intended meaning is recoverable.

## Dependencies

| Resource | Purpose |
|---|---|
| `shared/standards/` | Output and documentation conventions |
| `shared/templates/E2E-Test.md` | Canonical e2e test structure and rendering |
| `shared/checklists/E2E-Test-Review.md` | E2E test quality controls |
| `shared/knowledge/qa/` | Generic QA principles |
| `shared/knowledge/testing-techniques/` | Use-case and related test-design techniques |
| `shared/knowledge/domain/` | Business-process semantics when relevant |
| `shared/knowledge/api/` | Integration context when the source states an API handoff |

Project journey evidence overrides generic domain examples.

---

## Consumers

The output may be consumed by:

- e2e-focused QA execution;
- `coverage-reviewer` when reviewing journey coverage;
- `regression-impact` as existing e2e coverage evidence;
- `testcase-generator` only as a reference that a journey exists, without changing atomic `TC-*` ownership;
- workflows that generate or review e2e coverage;
- future platform adapters and deterministic exporters.

These are optional feedback paths, not a mandatory circular pipeline.

---

## Limitations

This skill does not:

- replace generic scenario or testcase generation;
- invent journeys, systems, integrations, roles, or postconditions;
- treat an isolated rule as an end-to-end flow;
- design visual-token checks, API contracts, or SQL validation;
- execute tests or choose an automation framework;
- create an execution schedule;
- claim complete project coverage from atomic `TC-*` cases alone.

---

## Validation

Validate that:

- `## E2E Tests` contains one canonical executable e2e table;
- every executable `E2E-*` appears exactly once as a row in that inventory;
- no `### E2E-*`/section-per-test rendering exists;
- each executable journey traces to an authoritative actor goal and stated steps;
- invented systems, integrations, or postconditions are absent;
- atomic `TC-*` cases are not duplicated unless the e2e row adds journey-level value;
- clarification-dependent journeys without an authoritative oracle are excluded from executable rows;
- requirement/design conflicts remain visible when both sources are supplied;
- all reported e2e counts reconcile with actual unique IDs/rows;
- the canonical e2e table remains readable and export-friendly;
- the output is actionable without requiring downstream consumers to reconstruct the journey.
