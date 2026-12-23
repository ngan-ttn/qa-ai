# Performance Test Generator

## Purpose

The `performance-test-generator` skill transforms authoritative performance requirements and workload context into structured performance-test coverage.

It owns performance-specific test design: response time, throughput, concurrency, load, stress, spike, endurance, capacity, and related non-functional checks. Generic functional scenario and testcase ownership remains in `scenario-generator` and `testcase-generator`. API contract expansion remains in `api-test-generator`. UI visual checks remain in `ui-test-generator`.

A functional `TC-*` suite can prove that a feature works and still leave stated performance objectives unverified.

---

## Capability

```text
Performance Requirement / SLA / Workload Context
        ↓
Establish Performance Scope and Source Authority
        ↓
Identify Stated Objectives, Workloads, and Metrics
        ↓
Derive Load / Stress / Spike / Endurance / Capacity Checks
        ↓
Keep Unstated Thresholds Out of Executable Rows
        ↓
Structured Performance Test Model
```

The skill produces executable performance tests. It does not become a second generic testcase generator, a load-test runner, or an infrastructure capacity plan.

---

## When To Use

Use this skill when:

- a requirement, SLA, SLO, or project source states a performance objective;
- QA needs load, stress, spike, endurance, capacity, or baseline performance coverage;
- a latency, throughput, concurrency, or resource objective must be verified;
- generic functional cases need performance-specific expansion against a stated oracle;
- the user or project asks for performance tests.

Do not use this skill to replace generic functional testcase generation, API contract design, or SQL validation. Do not invent a response-time target when the source states none.

---

## Input

### Required Input

At least one authoritative source that can establish a performance objective or the absence of one, such as:

- a requirement, SLA, SLO, acceptance criterion, or operational objective that states latency, throughput, concurrency, capacity, or stability behavior;
- Structured Requirement Analysis that preserves those performance statements;
- a user-provided project context that identifies the in-scope performance objective.

A functional requirement with no stated performance objective is not enough to invent a threshold.

### Optional Input

- Structured Requirement Analysis;
- Structured Business Rule Model;
- Structured Risk Analysis;
- Structured Test Case Model;
- Structured API Test Model;
- Structured E2E Test Model;
- workload mix, data volume, or environment constraints stated by the project;
- existing performance tests for reuse and duplication checks;
- monitoring or observability notes supplied as project context.

Existing functional coverage is supporting evidence. It is not a substitute for a stated performance objective.

---

## Processing

### Step 1 — Establish Performance Scope and Source Authority

Identify the in-scope operations, environment constraints, and authoritative performance source.

Classify:

- a requirement or SLA remains authoritative for thresholds, percentiles, throughput, concurrency, and duration;
- observed timings are evidence of current behavior, not a substitute for a missing objective;
- generic industry targets are not project requirements.

If the source states no performance objective, record that executable performance expected results cannot be established. Do not invent p95, concurrent-user counts, or duration.

### Step 2 — Identify Stated Objectives, Workloads, and Metrics

For each in-scope objective, identify only what the source supports:

- operation or journey under measurement;
- workload type: baseline, load, stress, spike, endurance, or capacity;
- stated metric and observation point;
- stated threshold, percentile, error budget, or comparison baseline;
- stated duration, ramp, or data volume.

Keep one primary performance objective per candidate.

### Step 3 — Derive Performance Checks

Create coverage for:

- stated load objectives;
- stated stress, spike, endurance, or capacity objectives;
- stated recovery or degradation behavior;
- stated resource or error-rate limits.

Use `shared/knowledge/api/Performance-Testing.md` when the surface is an API, and related timeout or rate-limit knowledge when the source makes those controls relevant. Techniques do not justify inventing missing thresholds.

### Step 4 — Separate Performance Coverage from Functional Coverage

Generic `TC-*` cases remain owned by `testcase-generator`. API contract cases remain owned by `api-test-generator`.

This skill adds performance-specific value:

- the stated metric is measured under a stated workload;
- the pass/fail oracle is the authoritative threshold or baseline;
- environment, data volume, and observation point are explicit when the source defines them.

Do not duplicate a functional `TC-*` or `API-*` case unless the performance row adds a performance oracle. Reference existing IDs when they identify the operation under measurement.

### Step 5 — Define Observable Performance Assertions

Specify checks a tester can observe:

- latency, throughput, error rate, or resource result against the stated oracle;
- stability or recovery only when the source defines that postcondition;
- monitoring results only when an authoritative oracle states them.

If the source does not define how a metric is observed, keep the assertion at the source's abstraction level and record observability as an execution dependency. Do not invent tools, dashboards, or infrastructure.

### Step 6 — Keep Unstated Thresholds Out of Executable Rows

Clarification-dependent objectives, missing workloads, unknown environments, and unstated thresholds stay outside executable `PERF-*` rows.

### Step 7 — Produce Structured Performance Test Model

Organize stable IDs, objective, test type, workload, metric/oracle, preconditions, steps, expected result, priority, and traceability in the canonical rendering defined below.

---

## Output

The canonical rendering follows `shared/templates/Performance-Test.md` and uses a **hybrid + table-oriented document**.

### Mandatory Canonical Representation

The complete executable performance inventory MUST be rendered as **one canonical Markdown table under `## Performance Tests`**.

- Each executable `PERF-*` MUST occupy one row.
- Do NOT render `### PERF-*` or other section-per-test blocks.
- Do NOT create a separate step table for each performance test.
- Ordered steps MUST remain inside the `Test Steps` cell using numbered text separated by `<br>`.
- Clarification-dependent objectives without an authoritative oracle MUST remain outside the executable `PERF-*` inventory.

The executable inventory uses these canonical columns:

| PERF Test ID | Objective | Test Type | Workload / Condition | Metric / Oracle | Preconditions / Setup | Test Steps | Expected Result | Priority | Traceability |
|---|---|---|---|---|---|---|---|---|---|

The performance table must preserve:

- stable PERF Test ID;
- objective and test type;
- workload or condition the source places in scope;
- metric and oracle grounded in the authoritative source;
- case-specific preconditions/setup;
- ordered executable steps;
- observable performance outcome;
- priority;
- traceability to requirements, SLAs, rules, and supporting functional cases where those IDs exist;
- uncertainty without inventing thresholds.

---

## Markdown Table Integrity Gate

Before delivery, validate the entire artifact against the canonical representation rules:

- The Performance Tests section MUST contain exactly one canonical executable performance inventory table.
- The header row, separator row, and every data row MUST contain the same number of cells.
- The performance table MUST have exactly the 10 canonical columns in the order shown above.
- Every column boundary MUST be represented by a pipe character.
- Ordered steps may use HTML line breaks inside a cell, but MUST NOT create nested tables or additional performance rows.
- Supporting inventory tables MUST also have valid, matching cell counts.
- Correct all malformed tables before delivery.

## Dependencies

| Resource | Purpose |
|---|---|
| `shared/standards/` | Output and documentation conventions |
| `shared/templates/Performance-Test.md` | Canonical performance test structure and rendering |
| `shared/checklists/Performance-Test-Review.md` | Performance test quality controls |
| `shared/knowledge/api/Performance-Testing.md` | API performance concepts, metrics, and limitations |
| `shared/knowledge/api/` | Timeout, rate-limit, and related API behavior when the source makes them relevant |
| `shared/knowledge/database/` | Database performance context when the source places persistence in scope |

Project SLAs and operational objectives override generic performance knowledge.

---

## Consumers

The output may be consumed by:

- performance-focused QA execution;
- `coverage-reviewer` when reviewing performance coverage;
- `regression-impact` as existing performance coverage evidence;
- workflows that generate or review performance coverage.

These are optional feedback paths, not a mandatory circular pipeline.

---

## Limitations

This skill does not:

- rewrite or replace the generic `TC-*` suite;
- invent latency, throughput, concurrency, duration, or percentile targets;
- execute load tests or generate production traffic;
- declare a performance defect without an agreed target or clear regression baseline;
- authorize disruptive testing in production or shared environments;
- approve release readiness.

---

## Validation

Validate that:

- every executable `PERF-*` traces to an authoritative performance objective or an explicit recorded gap;
- invented thresholds and workloads are absent;
- clarification-dependent objectives stay outside executable rows;
- the canonical performance table is used;
- reported counts reconcile with unique `PERF-*` IDs.
