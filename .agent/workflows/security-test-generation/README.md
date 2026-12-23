# Security Test Generation Workflow

## Purpose

The `security-test-generation` workflow coordinates security-test design from an authoritative security control plus sufficient requirement context.

It orchestrates `skills/security-test-generator`. Generic feature-level scenarios and test cases remain owned by `testcase-generation`. This workflow does not execute intrusive tests, invent controls, produce exploit procedures, or replace API, UI, or SQL specialization.

---

## When To Use

Use this workflow when:

- a requirement, policy, or project source states a security control;
- the user asks for security tests;
- existing functional coverage does not verify a stated authentication, authorization, data-protection, or abuse-control rule.

Do not use it to generate only isolated functional cases, invent a threat model, produce exploit procedures, or execute unauthorized testing.

---

## Input

### Required Input

The workflow requires:

1. an authoritative source that can establish a security control, or an explicit finding that no control is stated; and
2. enough requirement or project context to identify the protected operation, role, or asset.

If no security control can be established, the workflow must stop short of executable security rows and surface the missing control or role information.

### Optional Input

Supporting context may include:

- Structured Requirement Analysis;
- Structured Business Rule Model;
- Structured Test Case Model;
- Structured API Test Model;
- Structured Risk Analysis;
- existing security tests;
- explicit authorization and environment constraints.

---

## Workflow Flow

```text
Authoritative Security Source + Requirement Context
        ↓
Establish Security Scope
        ↓
Reuse or Produce Upstream Analysis When Needed
        ↓
Security Test Generation
        ↓
Structured Security Test Model
```

---

## Workflow Steps

### Step 1: Validate Security Input

Confirm the authoritative security source. Record missing roles, controls, or authorized scope explicitly. Do not invent a control to keep the workflow moving.

### Step 2: Establish Security Scope

Reuse a valid Requirement Analysis when it already exists. When it does not exist, execute `skills/requirement-analyzer` only as needed to preserve source-grounded security statements.

### Step 3: Generate Security Tests

Execute `skills/security-test-generator`. Keep generic `TC-*` ownership unchanged. Keep clarification-dependent controls outside executable `SEC-*` rows. Do not write exploit payloads or attack procedures.

The user-facing executable inventory MUST be rendered as **one canonical Markdown table under `## Security Tests`** as defined in `shared/templates/Security-Test.md`.

### Step 4: Validate Workflow Output

Validate that the security source is explicit, every executable `SEC-*` traces to a stated control, invented controls and exploit procedures are absent, the canonical table is used, and reported counts reconcile with unique IDs.

---

## Required Skills

| Skill | Purpose |
|---|---|
| `skills/security-test-generator` | Transform an authoritative security control into a structured security test model |

Conditional skills: execute `requirement-analyzer` when structured upstream analysis is not already available.

---

## Required Resources

| Resource | Purpose |
|---|---|
| `shared/standards/` | Artifact and output conventions |
| `shared/templates/Security-Test.md` | Security structure and canonical table rendering |
| `shared/checklists/Security-Test-Review.md` | Security quality controls |
| `shared/knowledge/api/Security-Testing.md` | Security-testing concepts and authorized-scope limits |

---

## Output

The workflow produces a Structured Security Test Model:

- Security tests — canonical hybrid + table-oriented output with one executable security inventory table under `## Security Tests`

The workflow does not execute security tests, authorize out-of-scope testing, or approve release readiness.

---

## Validation

The workflow is complete when:

- the authoritative security source is explicit;
- executable cases are traceable to stated controls;
- unsupported roles and controls remain uncertain;
- clarification-dependent controls stay outside executable rows;
- canonical security table rendering is used;
- reported counts reconcile with unique `SEC-*` IDs;
- output satisfies `security-test-generator` and `shared/templates/Security-Test.md`.
