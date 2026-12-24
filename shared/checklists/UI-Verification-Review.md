# UI Verification Review Checklist

## Purpose

The `UI-Verification-Review` checklist defines the validation criteria for assessing UI verification reports produced against Figma Inspect or another design oracle.

Its purpose is to ensure that verification results are source-grounded, evidence-backed, and compliant with the canonical report representation.

This checklist defines **what should be validated**. It does not define **how the UI is executed**.

---

## Scope

This checklist applies to structured UI verification artifacts.

Artifacts reviewed by this checklist include:

- Canonical verification inventory format
- Design-oracle authority
- Approved design baseline when regression execution is in scope
- Environment and viewport
- Pass / Fail / Blocked results
- Evidence, including screenshot comparison, console, and network records
- Defect proposals awaiting QC approval
- Requirement/design gaps
- Status-count reconciliation

---

## How To Use

Apply this checklist after the UI verification report has been completed.

- Verify all **MUST** criteria.
- Evaluate **SHOULD** criteria where applicable.
- Record review findings.
- Determine the final review result.

---

## Validation Categories

### 1. Canonical Format

| Validation Criteria | Level |
|---------------------|:-----:|
| `## Verification Results` contains exactly one canonical inventory table. | MUST |
| Every in-scope Check ID appears exactly once as a table row. | MUST |
| The table uses the 10 canonical columns in the required order. | MUST |
| No section-per-check rendering is used. | MUST |
| Check IDs reuse `UI-*` when a UI inventory is in scope, otherwise use `UV-*`. | MUST |

---

### 2. Source Grounding

| Validation Criteria | Level |
|---------------------|:-----:|
| Oracle values come from Figma Inspect, a Design Inventory produced from that Inspect readout, an existing UI expected result, or the owning requirement. When Figma is absent, another supplied design source may be the oracle. | MUST |
| If Figma exists but Inspect cannot be read, affected checks are Blocked rather than sampled from the running UI. | MUST |
| The running application is not used as the expected-result source. | MUST |
| A previous DevTools measurement is not used as the Playwright assertion oracle. | MUST |
| Unknown design facts are not asserted as Pass/Fail oracles. | MUST |
| When both a requirement and Figma/design are supplied, the report lists every gap between them. | MUST |
| A default visual tolerance or mask is not invented when the project does not supply one. | MUST |
| Visual-diff pixels are not treated as an automatic Fail without a project tolerance. | MUST |
| Severity is recorded only when the project defined a severity scale. | MUST |
| Oracle values were not changed to make a check pass. | MUST |
| When regression execution is in scope, the UI suite and baseline are identified and both were Approved before execution. | MUST |
| Defect proposals exist only for Fail rows with evidence and remain unfiled until QC approval. | MUST |
| When several QC-approved UI defects from the same screen and run are logged, they share one ticket and the `UI Defects` table. | MUST |

---

### 3. Execution and Evidence

| Validation Criteria | Level |
|---------------------|:-----:|
| The website, viewport, and designed state used for execution are identified. | MUST |
| Pass and Fail rows include evidence paths. | MUST |
| Evidence files are not fabricated. | MUST |
| Blocked rows record the blocker. | MUST |
| Secrets such as passwords are not written into the report. | MUST |
| Console and network errors are recorded as supporting evidence and are not used as design oracles. | MUST |
| Screenshot comparison files are stored as evidence. Pixel difference becomes Fail only when the project supplied a visual tolerance. | MUST |

---

### 4. Status and Counts

| Validation Criteria | Level |
|---------------------|:-----:|
| Status is only `Pass`, `Fail`, or `Blocked`. | MUST |
| Reported Pass, Fail, and Blocked counts reconcile with unique Check IDs. | MUST |
| Defect candidates are not filed unless the user requested bug logging. | SHOULD |

---

## Acceptance Criteria

| Review Result | Criteria |
|---------------|----------|
| **PASS** | All **MUST** criteria are satisfied. No critical review findings remain unresolved. |
| **FAIL** | One or more **MUST** criteria are not satisfied, or critical findings prevent reliable UI verification. |

---

## Common Review Findings

| Category | Typical Findings |
|----------|------------------|
| Source Grounding | Expected color taken from the running app instead of Figma |
| Evidence | Fail row without a screenshot or measurement file |
| Tolerance | Pixel-diff Fail with no project threshold |
| Format | Section-per-check rendering instead of one results table |
| Counts | Summary totals that do not match unique Check IDs |

---

## References

- `skills/ui-design-verifier/README.md`
- `shared/templates/UI-Verification-Report.md`
- `shared/templates/UI-Project-Profile.md`
- `shared/templates/Design-Inventory.md`
- `shared/templates/Design-Baseline.md`
- `shared/standards/UI-Design-Verification.md`
- `shared/standards/Execution.md`
