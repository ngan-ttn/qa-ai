# Performance Test

## Purpose

This template provides a structured approach for creating executable performance tests from authoritative SLAs, SLOs, and other stated performance objectives.

Its purpose is to define **how a stated performance objective should be verified**, without inventing thresholds, workloads, or tools.

---

## When to Use

Use this template when:

- Writing performance tests from a stated latency, throughput, concurrency, capacity, or stability objective.
- Covering load, stress, spike, endurance, or baseline checks that the source places in scope.
- Expanding functional cases with a performance oracle.
- Recording that a performance objective is missing rather than inventing a target.

---

## Canonical Output Format

Performance test documents use a **hybrid + table-oriented format**:

- suite-level context remains section-based;
- the complete executable performance inventory **MUST be represented by one canonical Markdown table** under `## Performance Tests`;
- each executable performance test **MUST occupy one row** in that canonical table;
- shared setup, workload notes, execution notes, open questions, and coverage summary remain sections when appropriate.

The canonical performance inventory **MUST NOT** be rendered as section-per-test content such as `### PERF-001`.

---

## File Name

The canonical performance artifact is named `Performance-Tests.md`.

When more than one performance file is kept for the same source, each file carries a version suffix starting at `v1.0`: `Performance-Tests-v1.0.md`.

---

## Template Structure

```text
# Performance Tests

## Performance Test Suite Summary

## Performance Source / Authority

## Shared Preconditions / Environment

## Performance Tests
    → one canonical performance table containing all executable PERF-* rows

## Shared Test Data / Dependencies

## Execution Notes

## Open Questions

## Coverage Summary
```

---

## Canonical Performance Test Table

| PERF Test ID | Objective | Test Type | Workload / Condition | Metric / Oracle | Preconditions / Setup | Test Steps | Expected Result | Priority | Traceability |
|---|---|---|---|---|---|---|---|---|---|
| PERF-001 | <stated performance objective> | Load | <stated workload or condition> | <stated metric and threshold or baseline> | <setup> | 1. <step><br>2. <step> | <observable result against the stated oracle> | High / Medium / Low | <REQ / SLA / TC / API IDs> |

### Mandatory Representation Rules

1. `## Performance Tests` **MUST contain one canonical Markdown table for the executable performance inventory**.
2. Every executable `PERF-*` **MUST appear as a row in that table**.
3. Do **not** create `### PERF-*` or equivalent section-per-test representations in canonical output.
4. Do **not** create a separate steps table for each performance test.
5. Ordered steps **MUST be written inside the `Test Steps` cell** using numbered text separated by `<br>`.
6. The `Expected Result` cell **MUST contain the authoritative performance outcome**. Thresholds and percentiles **MUST** come from the source when those checks are in scope.
7. Clarification-dependent objectives without an authoritative oracle **MUST NOT be promoted into executable `PERF-*` rows**.

### Column Rules

| Column | Requirement |
|---|---|
| PERF Test ID | Stable unique identifier, e.g. `PERF-001`. |
| Objective | Stated performance objective under verification. |
| Test Type | One primary type: Baseline, Load, Stress, Spike, Endurance, Capacity, or Other. |
| Workload / Condition | Stated users, request mix, duration, data volume, or other condition. Leave explicit when unknown. |
| Metric / Oracle | Stated metric and pass/fail oracle, such as p95 latency or error rate. |
| Preconditions / Setup | Required environment, data, and measurement access. |
| Test Steps | Ordered executable steps. Use `<br>` between numbered steps inside the Markdown table cell. |
| Expected Result | Observable performance outcome grounded in the authoritative source. |
| Priority | Execution/design priority preserved from risk or project context. |
| Traceability | Requirement, SLA, rule, or supporting case references that justify the case. |

---

## Writing Guidelines

- Do not invent response-time, throughput, concurrency, or duration targets.
- Do not treat a single observed timing as a requirement.
- Keep missing workloads, environments, and oracles as open questions.
- Do not authorize production or shared-environment load without stated permission.

---

## Expected Output

A completed performance-test artifact should:

- list every executable performance case in one canonical table;
- keep invented thresholds out of expected results;
- trace each case to a stated objective;
- support execution without regenerating the functional suite.

---

## Validation

Before delivery, verify that:

- every executable `PERF-*` appears exactly once;
- no threshold is fabricated;
- the defined-case count equals unique `PERF-*` rows;
- clarification-dependent objectives remain open questions.

---

## Related Templates

- `TestCase.md`
- `E2E-Test.md`
