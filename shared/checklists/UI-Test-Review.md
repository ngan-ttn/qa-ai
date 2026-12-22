# UI Test Review Checklist

## Purpose

The `UI-Test-Review` checklist defines the validation criteria for assessing the quality of structured UI test artifacts produced from Figma, design specifications, and other UI sources.

Its purpose is to ensure that UI tests are complete, source-grounded, executable, traceable, and compliant with the canonical UI test representation.

This checklist defines **what should be validated**. It does not define **how UI tests are created**.

---

## Scope

This checklist applies to structured UI test artifacts produced by QA engineers or AI capabilities.

Artifacts reviewed by this checklist include:

- Canonical UI test inventory format
- Design-source authority
- Screen, frame, and state coverage
- Visual property checks
- Visible copy and layout checks
- Expected results
- Traceability
- Open questions and source conflicts

---

## How To Use

Apply this checklist after the UI test artifact has been completed.

- Verify all **MUST** criteria.
- Evaluate **SHOULD** criteria where applicable.
- Record review findings.
- Determine the final review result.

---

## Validation Categories

### 1. Canonical Format

| Validation Criteria | Level |
|---------------------|:-----:|
| `## UI Tests` contains exactly one canonical inventory table. | MUST |
| Every executable `UI-*` appears exactly once as a table row. | MUST |
| The table uses the 10 canonical columns in the required order. | MUST |
| No `### UI-*` or section-per-test rendering is used. | MUST |
| Ordered steps use numbered text and `<br>` inside the `Test Steps` cell. | MUST |

---

### 2. Source Grounding

| Validation Criteria | Level |
|---------------------|:-----:|
| Each executable UI test traces to a Figma frame, design token, design spec, or other authoritative UI source. | MUST |
| Font size, color, spacing, and other visual expected results use values stated by the design source. | MUST |
| Unstated visual values are not invented from screenshots, generic UI practice, or implementation guesses. | MUST |
| When Figma is the only source, basic UI tests assert only what the design shows. | MUST |
| Requirement/design conflicts are recorded rather than silently resolved. | MUST |
| When both a requirement and Figma/design are supplied, the review lists every gap between them. | MUST |
| A default visual tolerance is not invented when the project does not supply one. | SHOULD |

---

### 3. Coverage

| Validation Criteria | Level |
|---------------------|:-----:|
| In-scope designed screens/frames are identified. | MUST |
| Designed states that are in scope have UI coverage or an explicit gap. | MUST |
| Required visual properties such as font size or color are covered when the project requires those checks and the design states the values. | MUST |
| Responsive or viewport variants are covered when the design or requirement places them in scope. | SHOULD |
| Undesigned states remain open questions rather than executable expected results. | MUST |

---

### 4. Executability

| Validation Criteria | Level |
|---------------------|:-----:|
| Each UI test has one primary objective. | MUST |
| Steps are ordered and executable by a qualified tester. | MUST |
| Expected results are observable or measurable against the design source. | MUST |
| Measurement method is not invented when the source does not define it. | SHOULD |
| Clarification-dependent visual checks without an oracle stay outside executable rows. | MUST |

---

### 5. Traceability and Counts

| Validation Criteria | Level |
|---------------------|:-----:|
| Traceability cites the design frame, token, or requirement that justifies the case. | MUST |
| Reported UI test counts reconcile with actual unique `UI-*` rows. | MUST |
| Generic functional cases are not duplicated unless the UI test adds design-specific value. | SHOULD |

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
| Source Grounding | Font size or color asserted without a design value |
| Coverage | Designed error/success frame not covered |
| Visual Checks | Layout checked, but required typography/color checks omitted |
| Conflict Handling | Figma and requirement disagree and the artifact silently picks one |
| Format | Section-per-test rendering instead of one `UI-*` table |

---

## References

- `skills/ui-test-generator/README.md`
- `shared/templates/UI-Test.md`
- `shared/standards/`
