# Performance Test Generation Workflow

## Purpose

The `performance-test-generation` workflow coordinates performance-test design from an authoritative performance objective plus sufficient requirement context.

It orchestrates `skills/performance-test-generator`. Generic feature-level scenarios and test cases remain owned by `testcase-generation`. This workflow does not execute load tests, invent thresholds, or replace API, UI, or SQL specialization.

---

## When To Use

Use this workflow when:

- a requirement, SLA, SLO, or project source states a performance objective;
- the user asks for performance tests;
- existing functional coverage does not verify a stated latency, throughput, concurrency, or stability objective.

Do not use it to generate only isolated functional cases, invent a performance target, or execute load tests.

---

## Input

### Required Input

The workflow requires:

1. an authoritative source that can establish a performance objective, or an explicit finding that no objective is stated; and
2. enough requirement or project context to identify the operation under measurement.

If no performance objective can be established, the workflow must stop short of executable performance rows and surface the missing threshold or workload information.

### Optional Input

Supporting context may include:

- Structured Requirement Analysis;
- Structured Business Rule Model;
- Structured Test Case Model;
- Structured API Test Model;
- Structured Risk Analysis;
- existing performance tests.

---

## Workflow Flow

```text
Authoritative Performance Source + Requirement Context
        ↓
Establish Performance Scope
        ↓
Reuse or Produce Upstream Analysis When Needed
        ↓
Performance Test Generation
        ↓
Structured Performance Test Model
```

---

## Workflow Steps

### Step 1: Validate Performance Input

Confirm the authoritative performance source. Record missing thresholds, workloads, or environments explicitly. Do not invent a target to keep the workflow moving.

### Step 2: Establish Performance Scope

Reuse a valid Requirement Analysis when it already exists. When it does not exist, execute `skills/requirement-analyzer` only as needed to preserve source-grounded performance statements.

### Step 3: Generate Performance Tests

Execute `skills/performance-test-generator`. Keep generic `TC-*` ownership unchanged. Keep clarification-dependent objectives outside executable `PERF-*` rows.

The user-facing executable inventory MUST be rendered as **one canonical Markdown table under `## Performance Tests`** as defined in `shared/templates/Performance-Test.md`.

### Step 4: Validate Workflow Output

Validate that the performance source is explicit, every executable `PERF-*` traces to a stated objective, invented thresholds are absent, the canonical table is used, and reported counts reconcile with unique IDs.

---

## Required Skills

| Skill | Purpose |
|---|---|
| `skills/performance-test-generator` | Transform an authoritative performance objective into a structured performance test model |

Conditional skills: execute `requirement-analyzer` when structured upstream analysis is not already available.

---

## Required Resources

| Resource | Purpose |
|---|---|
| `shared/standards/` | Artifact and output conventions |
| `shared/templates/Performance-Test.md` | Performance structure and canonical table rendering |
| `shared/checklists/Performance-Test-Review.md` | Performance quality controls |
| `shared/knowledge/api/Performance-Testing.md` | Performance concepts and limitations |

---

## Output

The workflow produces a Structured Performance Test Model:

- Performance tests — canonical hybrid + table-oriented output with one executable performance inventory table under `## Performance Tests`

The workflow does not execute performance tests or approve release readiness.

---

## Validation

The workflow is complete when:

- the authoritative performance source is explicit;
- executable cases are traceable to stated objectives;
- unsupported thresholds remain uncertain;
- clarification-dependent objectives stay outside executable rows;
- canonical performance table rendering is used;
- reported counts reconcile with unique `PERF-*` IDs;
- output satisfies `performance-test-generator` and `shared/templates/Performance-Test.md`.
