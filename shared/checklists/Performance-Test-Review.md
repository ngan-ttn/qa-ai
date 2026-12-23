# Performance Test Review Checklist

## Purpose

The `Performance-Test-Review` checklist defines the validation criteria for assessing structured performance-test artifacts produced from authoritative performance objectives.

Its purpose is to ensure that performance tests are source-grounded, executable, traceable, and free of invented thresholds.

This checklist defines **what should be validated**. It does not define **how performance tests are created or executed**.

---

## Scope

This checklist applies to structured performance-test artifacts produced by QA engineers or AI capabilities.

---

## How To Use

Apply this checklist after the performance-test artifact has been completed.

- Verify all **MUST** criteria.
- Evaluate **SHOULD** criteria where applicable.
- Record review findings.
- Determine the final review result.

---

## Validation Categories

### 1. Canonical Format

| Validation Criteria | Level |
|---|:---:|
| `## Performance Tests` contains exactly one canonical inventory table. | MUST |
| Every executable `PERF-*` appears exactly once as a table row. | MUST |
| The table uses the 10 canonical columns in the required order. | MUST |
| No `### PERF-*` or section-per-test rendering is used. | MUST |

### 2. Source Grounding

| Validation Criteria | Level |
|---|:---:|
| Each executable performance test traces to a stated objective, SLA, or baseline. | MUST |
| Thresholds, percentiles, concurrency, duration, and workloads are not invented. | MUST |
| A missing objective remains an open question rather than an executable row. | MUST |
| Observed timings are not treated as requirements. | MUST |

### 3. Coverage and Executability

| Validation Criteria | Level |
|---|:---:|
| In-scope performance objectives are identified or an explicit gap is recorded. | MUST |
| Each case has one primary performance objective. | MUST |
| Steps are executable by a qualified tester. | MUST |
| Expected results are observable against the stated oracle. | MUST |
| Unstated tools or infrastructure are not invented as the observation method. | SHOULD |

### 4. Traceability and Counts

| Validation Criteria | Level |
|---|:---:|
| Traceability cites the requirement, SLA, or supporting case that justifies the check. | MUST |
| Reported performance counts reconcile with actual unique `PERF-*` rows. | MUST |

---

## Acceptance Criteria

| Review Result | Criteria |
|---|---|
| **PASS** | All **MUST** criteria are satisfied. No critical review findings remain unresolved. |
| **FAIL** | One or more **MUST** criteria are not satisfied, including invented thresholds or missing defined objectives. |

---

## Common Review Findings

| Category | Typical Findings |
|---|---|
| Source Grounding | A p95 target added without a source statement |
| Coverage | A stated SLA left only as a functional `TC-*` case |
| Executability | Expected result invents a monitoring tool the source does not name |
| Format | Section-per-test rendering instead of one `PERF-*` table |

---

## References

- `skills/performance-test-generator/README.md`
- `shared/templates/Performance-Test.md`
- `shared/knowledge/api/Performance-Testing.md`
