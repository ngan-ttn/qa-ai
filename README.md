# QA-AI

> **A reusable, platform-independent AI framework for Software Quality Assurance**

QA-AI is a structured framework for enabling AI systems to perform software Quality Assurance activities consistently using reusable QA knowledge, skills, workflows, standards, and deterministic tooling.

Instead of embedding QA behavior inside long platform-specific prompts, QA-AI separates reusable QA capabilities into maintainable framework components that local AI runtimes consume directly from this repository.

---

## Vision

Build a reusable QA framework where QA knowledge and capabilities remain independent from individual AI models and platforms while producing consistent, traceable, and maintainable QA outputs across supported execution environments.

---

## Goals

- Build reusable QA knowledge and capabilities.
- Standardize AI-generated QA artifacts.
- Separate QA knowledge from platform-specific prompting.
- Reduce duplicated prompt engineering.
- Define reusable QA skills and workflows.
- Support measurable QA output quality.
- Provide deterministic validation, export, workspace, and execution tooling.
- Support local AI runtimes without redefining canonical QA behavior.
- Keep framework components maintainable, reviewable, and extensible.

---

## Core Architecture

QA-AI separates QA behavior into reusable framework layers.

```text
Standards and Conventions
        ↓
Knowledge and Templates
        ↓
Skills
        ↓
Workflows
        ↓
Examples
        ↓
Datasets and Evaluation
        ↓
Deterministic Tooling
        ↓
Platform Integration
```

| Component | Responsibility |
|---|---|
| Standards | Define shared documentation, naming, metadata, output, and prompt conventions. |
| Templates | Define reusable structures for QA artifacts. |
| Checklists | Provide reusable quality-review criteria. |
| Knowledge | Provide reusable QA, testing, API, database, and domain knowledge. |
| Skills | Define focused reusable QA capabilities with explicit input/output contracts. |
| Workflows | Coordinate multiple QA capabilities into ordered processes. |
| Scripts | Provide deterministic validation, export, workspace, and execution utilities. |
| Workspace | Persist project/feature sources and generated QA artifacts. |
| Platform Integration | Local runtimes open the repository root via `CLAUDE.md` / `.cursor/` without redefining QA semantics. |

Detailed architecture is defined in `FRAMEWORK.md`.

---

## Repository Structure

```text
QA-AI/
├── README.md
├── FRAMEWORK.md
├── CHANGELOG.md
├── VERSION
├── LICENSE
├── manifest.json
│
├── shared/
│   ├── standards/
│   ├── templates/
│   ├── checklists/
│   ├── prompt-patterns/
│   ├── knowledge/
│   └── glossary/
│
├── skills/
├── workflows/
├── scripts/
├── workspace/
├── CLAUDE.md
├── .cursor/
└── .agent/
```

`.agent/` is a portable snapshot (`rules/`, `commands/`, `skills/`, `workflows/`, `shared/`) for reuse in other AI runtimes or projects. Root `skills/`, `workflows/`, and `shared/` remain the canonical source of truth in this repository.

### `shared/`

Contains reusable assets shared across skills and workflows: standards, templates, checklists, prompt patterns, glossary content, and the frozen knowledge library.

### `skills/`

Contains the canonical QA skill library.

Current baseline: **19 skills**. The original frozen set contains 11 skills; `ui-test-generator` is the specialized UI/Figma test-design skill, `ui-design-analyzer` inspects confirmed design facts, `ui-design-verifier` executes a running UI against that design oracle, `e2e-test-generator` is the specialized end-to-end skill, `smoke-test` selects a post-release smoke subset from the existing inventory, `acceptance-evidence` packages image/video evidence of executed defined test cases, `performance-test-generator` designs performance tests from stated objectives, and `security-test-generator` designs security tests from stated controls.

```text
Requirement Understanding
├── requirement-analyzer
├── business-rule-extractor
└── risk-analyzer

Test Design
├── scenario-generator
├── testcase-generator
├── test-data-generator
└── e2e-test-generator

Quality Assessment
├── coverage-reviewer
├── regression-impact
├── bug-report-reviewer
├── smoke-test
└── acceptance-evidence

Technical Validation
├── api-test-generator
├── sql-validation
├── ui-test-generator
├── ui-design-analyzer
├── ui-design-verifier
├── performance-test-generator
└── security-test-generator
```

`regression-impact` is the canonical regression capability. A separate broad `regression-analyzer` skill is intentionally excluded to avoid overlapping ownership.

### `workflows/`

Contains the canonical multi-step QA workflows.

```text
workflows/
├── ticket-intake/
├── bug-verification/
├── bug-logging/
├── testcase-generation/
├── testcase-quality-review/
├── regression-analysis/
├── e2e-test-generation/
├── ui-design-setup/
├── ui-regression-execution/
├── ui-design-verification/
├── smoke-test-selection/
├── acceptance-evidence-packaging/
├── performance-test-generation/
├── security-test-generation/
└── sql-validation-generation/
```

Current baseline: **15 workflows**.

### `scripts/`

Contains the frozen deterministic tooling baseline.

```text
scripts/
├── validation/
├── knowledge/
├── prompts/
├── workflows/
├── export/
├── utils/
├── workspace/
├── execution/
└── change_intelligence/
```

These scripts validate repository contracts and support export, workspace, execution, and change-intelligence checks.

### Runtime entrypoints

Local AI runtimes open this repository directly and use root entrypoints:

```text
CLAUDE.md          → Claude Code project instructions
.cursor/rules/     → Cursor always-on / task rules
.cursor/commands/  → Cursor slash commands
AGENTS.md          → optional GPT Codex instructions when present
```

These files route to `skills/`, `workflows/`, and `shared/`. They do not redefine canonical QA semantics.

For a portable pack that can be copied into another project, use `.agent/` (see `.agent/README.md`).

Running-UI inspect uses a runtime adapter. In this repository the local Playwright adapter is `tools/playwright-ui`. Playwright Test executes an approved UI suite. Playwright MCP is optional for exploration. Figma MCP is the design reader when available. Canonical skills remain independent of those connectors. If Figma exists and Inspect cannot be read, setup and verification stop at `Blocked`.

---

## Core Concepts

| Concept | Description |
|---|---|
| Knowledge | Reusable information used to support QA reasoning. |
| Skill | A focused reusable QA capability with explicit ownership and contract. |
| Workflow | An ordered process coordinating QA capabilities. |
| Template | A standardized structure for QA artifacts. |
| Checklist | Criteria used to review QA artifact quality. |
| Standard | Shared framework conventions and rules. |
| Example | A representative input/output reference. |
| Dataset | Controlled data used for examples, evaluation, and benchmarking. |
| Golden Output | A canonical reference used to evaluate expected QA output characteristics. |
| Fixture Model | A reusable definition of controlled execution context. |
| Benchmark Definition | A canonical definition of how a comparison should be performed. |
| Adapter | A platform-native integration layer that consumes the canonical QA-AI core. |

Detailed terminology is defined in `FRAMEWORK.md` and `shared/glossary/`.

---

## Framework Capabilities

The current canonical framework supports reusable definitions and quality gates for:

- requirement analysis;
- business-rule extraction;
- QA risk analysis;
- test-scenario generation;
- executable test-case generation;
- test-data design;
- coverage review;
- regression impact analysis;
- bug-report review;
- API-specific test design;
- SQL/database validation from stated persistence outcomes;
- UI/Figma visual test design;
- UI/Figma design inspection through Figma Inspect;
- running-UI verification against a Figma Inspect design oracle, adapted per project through a UI Project Profile;
- UI design setup with QC approval of the suite and design baseline;
- UI regression execution of an approved suite through Playwright Test;
- performance-test design from stated objectives;
- security-test design from stated controls;
- acceptance evidence packaging for executed defined test cases;
- testcase quality review;
- controlled artifact evaluation and benchmarking;
- deterministic repository validation and export;
- multi-platform runtime integration.

---

## Source Priority and Grounding

QA-AI preserves this precedence across supported runtimes:

```text
Authoritative project requirement / Figma or design source / project context
        ↓
Applicable canonical workflow
        ↓
Owning canonical skill
        ↓
Applicable shared standards / templates / checklists / knowledge
        ↓
Platform adapter guidance
        ↓
Generic model knowledge
```

Missing project information must remain explicit. QA-AI does not treat common practice as project fact and does not invent project-specific behavior, thresholds, schemas, dependencies, roles, status values, expected results, API contracts, or implementation details.

---

## Documentation

Operational contracts live in:

| Document | Purpose |
|---|---|
| `FRAMEWORK.md` | Framework operating model |
| `CLAUDE.md` | Claude Code root instructions |
| `.cursor/rules/` | Cursor root rules |
| `skills/` / `workflows/` | Capability and orchestration contracts |
| `shared/` | Standards, templates, checklists, knowledge |

---

## Getting Started

### 1. Clone the repository

```bash
git clone <repository-url>
```

### 2. Read the core contracts

Recommended order:

1. `README.md`
2. `FRAMEWORK.md`
3. `CLAUDE.md` or `.cursor/rules/`
4. `skills/README.md` and `workflows/README.md`

### 3. Explore reusable QA behavior

```text
shared/
skills/
workflows/
workspace/
```

### 4. Run operational validation

Representative validation entry points include:

```bash
python scripts/validation/validate_structure.py
python scripts/validation/validate_metadata.py
python scripts/validation/validate_links.py
python scripts/validation/validate_outputs.py
python scripts/knowledge/validate_catalog.py
```

---

## Platform Integration

Supported local runtimes open the QA-AI repository root and edit files in place.

| Platform | Integration Model | Status |
|---|---|---|
| Claude Code | Repository-root `CLAUDE.md` + canonical repository paths | Active |
| Cursor | Repository-root `.cursor/rules/*.mdc` + `.cursor/commands/*.md` | Active |
| GPT Codex | Repository-root `AGENTS.md` when present + canonical repository paths | Optional |

ChatGPT Custom GPT Knowledge-upload packaging is not part of the current operating model.

Canonical QA behavior remains owned by `FRAMEWORK.md`, `skills/`, `workflows/`, and `shared/`.

---

## Design Principles

### Knowledge First

QA behavior should be supported by explicit reusable knowledge rather than hidden inside prompts.

### Single Responsibility

Each framework component has a clear responsibility and avoids unnecessary overlap.

### Documentation First

Important framework behavior is documented before downstream automation depends on it.

### Reusability

Knowledge, skills, workflows, and evaluation definitions are reusable across contexts and supported runtimes.

### Platform Independence

Canonical QA behavior does not depend on ChatGPT, Claude, Cursor, or another specific AI runtime.

### Standardization

QA outputs follow shared conventions, templates, and quality criteria.

### Traceability

Generated QA artifacts remain traceable to source requirements, rules, assumptions, and upstream artifacts where applicable.

### Validation Before Expansion

Stable framework layers are reviewed and quality-gated before downstream expansion.

---

## Current Implementation Status

The implemented and quality-gated baseline currently covers **Phase 1 through Phase 13**.

| Phase | Status |
|---|---|
| Phase 1 — Framework Foundation | Completed |
| Phase 2 — Shared Standards and Foundations | Completed |
| Phase 3 — Workflow Library | Completed |
| Phase 4 — Skill Library Foundation | Completed |
| Phase 5 — Knowledge Foundation | Completed |
| Phase 6 — Examples and End-to-End Validation | Completed |
| Phase 7 — Framework Integration and Validation | Completed |
| Phase 8 — Datasets and Evaluation | Frozen |
| Phase 9 — Repository Completion and Alignment | Completed |
| Phase 10 — Knowledge Library Completion | Frozen |
| Phase 11 — Skill Library Expansion | Frozen |
| Phase 12 — Scripts Implementation | Frozen |
| Phase 13 — Platform Integration | Frozen |

Current frozen baseline:

```text
Canonical Skill Library: 11
Canonical Workflows: 3
Knowledge Baseline: 181 articles
Local runtimes: Claude Code + Cursor (+ optional GPT Codex via AGENTS.md)
```

---

## Current Scope

This repository is oriented to operational QA artifact generation.

Local AI runtimes open the repository root, follow `skills/` and `workflows/`, and persist deliverables under `workspace/`.

---

## Versioning

Repository-level version: `VERSION`  
Release/change history: `CHANGELOG.md`

---

## Contributing

Before modifying framework components, review:

- `FRAMEWORK.md`
- `skills/README.md`
- `workflows/README.md`
- `shared/standards/`

Changes should preserve established ownership boundaries, source priority, and artifact contracts.

---

## Project Status

**Active — local-first operational baseline**

Operational focus:

- canonical skills and workflows;
- workspace persistence for project artifacts;
- local runtime entrypoints (`CLAUDE.md`, `.cursor/`, optional `AGENTS.md`);
- deterministic validation/export/execution tooling.

---

## License

QA-AI is released under the MIT License. Repository licensing terms are defined in `LICENSE`.

---

## Summary

QA-AI provides a structured, reusable foundation for AI-assisted Software Quality Assurance.

```text
QA Knowledge
    ↓
Standards and Templates
    ↓
Canonical Skills
    ↓
Canonical Workflows
    ↓
Workspace Artifacts
    ↓
Deterministic Scripts
```

Local AI runtimes open this repository and consume the canonical core directly.
