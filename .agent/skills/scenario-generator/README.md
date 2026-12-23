# Scenario Generator

## Purpose

The `scenario-generator` skill transforms structured requirement/business-rule context into a structured test scenario model.

It owns scenario-level test design: identifying what behaviors and conditions need coverage. It does not generate executable test cases, API-specialized technical test definitions, SQL validation logic, or concrete test datasets.

---

## Capability

```text
Structured Requirement / Business Rules
        ↓
Establish Coverage Scope
        ↓
Derive Behavioral Scenarios
        ↓
Apply Relevant Test-Design Techniques
        ↓
Incorporate Risk Priorities
        ↓
Organize and Trace Scenarios
        ↓
Structured Test Scenario Model
```

---

## When To Use

Use this skill when structured requirement or business-rule context is available and behavior needs to be decomposed into traceable test scenarios before detailed testcase generation.

---

## Input

### Required Input

At least one sufficiently structured authoritative source:

- Structured Business Rule Model; or
- Structured Requirement Analysis containing enough behavior to derive scenarios.

### Optional Input

- Structured Risk Analysis;
- original requirements/acceptance criteria;
- user flows/state models;
- Figma or another design source for visible UI flows when supplied;
- domain context;
- API/interface context;
- known constraints and dependencies;
- existing coverage for reuse/gap analysis.

---

## Processing

### Step 1 — Establish Coverage Scope

Identify actors, behaviors, rules, states, boundaries, dependencies, and unresolved assumptions that constrain scenario generation.

### Step 2 — Derive Core Scenarios

Identify positive, negative, alternate, exception, permission, state, and dependency scenarios supported by the inputs.

### Step 3 — Apply Test-Design Techniques

Use relevant techniques such as equivalence partitioning, boundary analysis, decision tables, state transitions, use-case testing, risk-based testing, or experience-based techniques when applicable. Techniques guide derivation; they do not justify inventing missing rules.

### Step 4 — Incorporate Risk

When Structured Risk Analysis exists, ensure high-priority risks have scenario-level coverage and preserve risk traceability. Risk prioritizes coverage but does not replace requirement/rule evidence.

### Step 5 — Organize Scenario Relationships

Group scenarios by feature/flow/behavior and identify relationships, prerequisites, mutually exclusive paths, and reusable coverage.

### Step 6 — Detect Gaps and Duplication

Identify missing, duplicate, conflicting, or ambiguous scenario coverage and surface clarification questions.

### Step 7 — Produce Structured Test Scenario Model

Provide stable IDs, objective, traceability, conditions, expected behavior at scenario level, priority/risk context, and assumptions.

---

## Output

The canonical rendering follows `shared/templates/Scenario.md` and uses a **hybrid document with a table-oriented Test Scenarios section**.

The scenario inventory should use these canonical columns:

| Scenario ID | Module / Feature | Scenario | Type | Preconditions / Conditions | Expected Behavior | Requirement / Rule Traceability | Risk Traceability | Priority |
|---|---|---|---|---|---|---|---|---|

Supporting scope, assumptions, out-of-scope items, open questions, and coverage summary remain section-based.

The scenario table must preserve:

- stable Scenario ID;
- concise objective/title;
- module/feature grouping;
- scenario type;
- requirement/rule traceability;
- risk traceability where available;
- actor/preconditions/conditions;
- expected behavior at scenario level;
- priority;
- uncertainty without inventing executable detail.

---

## Markdown Table Integrity Gate

Before delivery, validate every Markdown table in the artifact, including supporting tables:

- The header row, separator row, and every data row MUST contain the same number of cells.
- Every column boundary MUST be represented by a pipe character; never concatenate adjacent column labels into one header cell.
- The Scenario table MUST use the canonical column names and order listed above.
- If a table is malformed, correct it before delivery; readability must not depend on a reviewer reconstructing merged or missing columns.

## Dependencies

| Resource | Purpose |
|---|---|
| `shared/standards/` | Output/documentation conventions |
| `shared/templates/` | Scenario artifact structure and canonical rendering |
| `shared/checklists/` | Scenario review controls |
| `shared/prompt-patterns/` | Reusable generation reasoning |
| `shared/knowledge/testing-techniques/` | Test-design techniques |
| `shared/knowledge/qa/` | Generic QA context |
| `shared/knowledge/domain/` | Business semantics when relevant |
| `shared/knowledge/api/` | API context without taking API-specialized ownership |
| `shared/knowledge/database/` | Data/persistence context without generating SQL validation |

---

## Consumers

The output may be consumed by:

- `testcase-generator`;
- `test-data-generator`;
- `coverage-reviewer`;
- `api-test-generator` when generic scenarios require API-specific expansion;
- `ui-test-generator` when generic scenarios require Figma/design-based UI or visual expansion;
- `e2e-test-generator` when a stated actor journey needs executable end-to-end coverage;
- `regression-impact` as existing coverage evidence;
- testcase-generation and regression workflows.

---

## Limitations

This skill does not:

- analyze raw requirements as its primary responsibility;
- extract business rules;
- generate executable detailed test cases;
- generate API-specific request/response test definitions;
- write SQL validation queries;
- create concrete test datasets;
- perform coverage review or regression impact analysis.

---

## Validation

Validate that:

- scenarios trace to supported requirements/rules/risks;
- each scenario row has a clear primary coverage objective;
- relevant positive, negative, boundary, state, permission, exception, and dependency behavior is considered;
- test-design techniques are applied only where relevant;
- high-priority risks are represented when risk input exists;
- duplicates are minimized without collapsing materially different outcomes;
- ambiguity and missing rules are explicit;
- scenario detail stops before executable testcase-level implementation;
- the canonical scenario table remains readable and export-friendly;
- downstream consumers can use the model without reconstructing its traceability.
