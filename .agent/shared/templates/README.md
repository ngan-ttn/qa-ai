# Templates

## Overview

The `shared/templates/` directory contains reusable templates for common QA artifacts and AI-assisted documentation.

Each template provides a standardized document structure that can be adapted to different projects while remaining consistent with repository standards.

---

## Template Catalog

| Template | Purpose | Canonical Core Format |
|---|---|---|
| `Requirement-Analysis.md` | Analyze requirements and identify testable information before test design. | Section-based with tables where useful |
| `Business-Rule.md` | Extract, organize, and document business rules from requirements. | Hybrid + rule inventory table |
| `Risk-Analysis.md` | Identify testing risks, impacts, assumptions, and mitigation focus. | Hybrid + risk register table |
| `Scenario.md` | Define high-level test scenarios covering functional and business behaviors. | Hybrid + scenario inventory table |
| `TestCase.md` | Create detailed and executable test cases for validation. | Hybrid + executable testcase table |
| `UI-Test.md` | Create executable UI tests from Figma/design, including visual checks such as font size and color. | Hybrid + executable UI test table |
| `UI-Project-Profile.md` | Record project-specific Figma, Inspect, website, screen, viewport, frame, and environment inputs. | Section-based with required-input table |
| `Design-Inventory.md` | Record confirmed design facts from Figma Inspect or another design source. This inventory is the design specification. | Hybrid + design-fact table |
| `Design-Baseline.md` | Record the QC-approved design baseline for UI regression execution. | Section-based with baseline-input table |
| `UI-Verification-Report.md` | Record Pass/Fail/Blocked results of a running UI against a design oracle. | Hybrid + verification-result table |
| `E2E-Test.md` | Create executable end-to-end tests from authoritative actor journeys. | Hybrid + executable e2e test table |
| `Smoke-Test.md` | Select a post-release smoke subset from the existing confirmed test inventory. | Hybrid + smoke-scope reference table |
| `Performance-Test.md` | Create executable performance tests from stated SLAs and performance objectives. | Hybrid + executable performance test table |
| `Security-Test.md` | Create executable security tests from stated controls, roles, and policies. | Hybrid + executable security test table |
| `SQL-Validation.md` | Create executable database/SQL validations from stated persistence outcomes. | Hybrid + executable SQL validation table |
| `Acceptance-Evidence.md` | Package image/video evidence for executed defined test cases. | Hybrid + evidence inventory table |
| `Regression.md` | Define regression impact and revalidation scope after change. | Hybrid + regression-impact table |
| `Bug-Report.md` | Log a defect ticket with the canonical title and body structure. | Section-based |
| `Knowledge-Article.md` | Structure reusable knowledge articles. | Section-based |

---

## Table-Oriented QA Artifacts

Business Rules, Risk Analysis, Test Scenarios, Test Cases, UI Tests, Design Inventory, UI Verification Report, E2E Tests, Performance Tests, Security Tests, SQL Validations, Smoke Test Scope, Acceptance Evidence, and Regression Analysis represent collections of comparable QA records. Their core inventories therefore use canonical Markdown tables.

Document-level context remains in surrounding sections when useful. The table is the canonical record representation and should not be replaced by repeated per-item subsections in normal generated output.

This improves:

- Manual QC scanability and review;
- stable ID and traceability visibility;
- comparison across related artifacts;
- spreadsheet/test-management export;
- deterministic downstream processing.

Platform adapters may transform presentation, but they must preserve the semantic fields defined by the canonical template.

---

## Recommended Artifact Flow

```text
Requirement Analysis
          ↓
Business Rules
          ↓
Risk Analysis (when applicable)
          ↓
Test Scenarios
          ↓
Test Cases
```

E2E Tests are journey-driven and are produced when an authoritative actor journey is stated. They supplement, rather than replace, feature-level Test Cases. Performance Tests are produced when a stated performance objective exists. Security Tests are produced when a stated security control exists. SQL Validations are produced when a stated persistence outcome exists. Smoke Test Scope reuses existing executable IDs after a build or release; it does not replace the testcase suite. Acceptance Evidence packages image/video proof of executed defined cases; scenario grouping does not reduce the defined inventory. Regression Analysis is change-driven and consumes an authoritative change delta plus relevant baseline context/coverage. Bug Reports are execution/defect artifacts rather than a mandatory next stage of testcase generation.

Individual templates may also be used independently when their required inputs are available.

---

## Usage

When creating an artifact:

1. Select the template that matches the intended artifact.
2. Preserve the canonical core fields and format.
3. Replace placeholder content with source-grounded project information.
4. Keep unsupported behavior in assumptions/open questions rather than inventing expected results.
5. Remove only optional surrounding sections that are genuinely not applicable; do not remove required canonical table columns casually.
6. Keep the output aligned with `shared/standards/Output.md`.

---

## Related Standards

All templates should comply with:

- `shared/standards/Metadata.md`
- `shared/standards/Naming.md`
- `shared/standards/Documentation.md`
- `shared/standards/Output.md`
- `shared/standards/Prompt.md`
