# Security Test Generator

## Purpose

The `security-test-generator` skill transforms authoritative security requirements, roles, and trust-boundary context into structured security-test coverage.

It owns dedicated security test design: authentication, authorization, session and token handling, data exposure, input handling, abuse controls, and security-sensitive error behavior. Generic functional scenario and testcase ownership remains in `scenario-generator` and `testcase-generator`. API contract expansion remains in `api-test-generator`. UI visual checks remain in `ui-test-generator`.

A functional `TC-*` suite can prove that a happy-path role can complete a task and still leave stated security controls unverified.

---

## Capability

```text
Security Requirement / Role / Trust-Boundary Context
        ↓
Establish Security Scope and Source Authority
        ↓
Identify Assets, Roles, and Stated Controls
        ↓
Derive Authentication, Authorization, Exposure, and Abuse Checks
        ↓
Keep Unstated Controls and Exploit Procedures Out of Executable Rows
        ↓
Structured Security Test Model
```

The skill produces executable security tests at QA verification level. It does not become a second generic testcase generator, a penetration-test playbook, or an exploit procedure.

---

## When To Use

Use this skill when:

- a requirement, policy, or project source states a security control;
- QA needs dedicated authentication, authorization, session, data-exposure, or abuse-control coverage;
- protected operations, sensitive data, admin functions, or multi-role access must be verified;
- generic functional cases need security-specific expansion against a stated oracle;
- the user or project asks for security tests.

Do not use this skill to replace generic functional testcase generation, API contract design, or specialist penetration testing. Do not produce exploit payloads, credential-attack procedures, or unauthorized scanning.

---

## Input

### Required Input

At least one authoritative source that can establish a security control or the absence of one, such as:

- a requirement, policy, acceptance criterion, or security rule that states authentication, authorization, data protection, session, or abuse-control behavior;
- Structured Requirement Analysis that preserves those security statements;
- a user-provided project context that identifies in-scope roles, assets, or controls.

A functional requirement with no stated security control is not enough to invent a threat model or a control.

### Optional Input

- Structured Requirement Analysis;
- Structured Business Rule Model;
- Structured Risk Analysis;
- Structured Test Case Model;
- Structured API Test Model;
- Structured UI Test Model;
- role, permission, tenant, or data-classification context stated by the project;
- existing security tests for reuse and duplication checks;
- explicit authorization and environment constraints for later execution.

Existing functional coverage is supporting evidence. It is not a substitute for a stated security control.

---

## Processing

### Step 1 — Establish Security Scope and Source Authority

Identify in-scope assets, roles, surfaces, and the authoritative security source.

Classify:

- a requirement or policy remains authoritative for controls, roles, and permitted behavior;
- observed UI restrictions are not proof of server-side enforcement unless the source states that enforcement;
- generic OWASP categories are checklists, not project requirements.

If the source states no security control, record that executable security expected results cannot be established. Do not invent authentication schemes, roles, or encryption rules.

### Step 2 — Identify Assets, Roles, and Stated Controls

For each in-scope control, identify only what the source supports:

- protected asset or operation;
- actor or role;
- stated authentication, authorization, session, data, or abuse rule;
- stated safe failure or rejection behavior;
- stated surface: UI, API, session, data, or configuration.

Keep one primary security objective per candidate.

### Step 3 — Derive Security Checks

Create coverage for stated controls such as:

- missing, invalid, expired, or unauthorized credentials;
- role, ownership, tenant, or function-level access;
- data exposure in responses, errors, or visible UI;
- input handling that must fail safely;
- stated rate, upload, or abuse limits;
- session or token lifecycle when the source defines it.

Use `shared/knowledge/api/Security-Testing.md`, `Authentication.md`, and `Authorization.md` when those surfaces are in scope. Knowledge does not justify inventing missing controls.

Security test steps describe the verification a qualified tester performs. They do not include exploit code, attack payloads, credential-stuffing procedures, denial-of-service steps, or instructions for unauthorized access.

### Step 4 — Separate Security Coverage from Functional Coverage

Generic `TC-*` cases remain owned by `testcase-generator`. API contract cases remain owned by `api-test-generator`.

This skill adds security-specific value:

- the stated control is verified, including negative and unauthorized paths the source requires;
- access is checked independently of UI hiding when the source requires server-side or API enforcement;
- the pass/fail oracle is the stated secure outcome.

Do not duplicate a functional `TC-*` or `API-*` case unless the security row adds a security oracle. Reference existing IDs when they identify the operation under check.

### Step 5 — Define Observable Security Assertions

Specify checks a tester can observe:

- access granted or denied according to the stated control;
- protected data absent from an unauthorized result;
- error behavior that does not expose internals when the source requires safe failure;
- session or lock behavior only when the source defines it.

If the source does not define how enforcement is observed, keep the assertion at the source's abstraction level and record observability as an execution dependency. Do not invent logs, headers, or stores.

### Step 6 — Keep Unstated Controls Out of Executable Rows

Clarification-dependent controls, unknown roles, missing authorization scope, and unstated secure-failure behavior stay outside executable `SEC-*` rows.

Intrusive or destructive checks remain blocked until the project states authorized scope and a safe environment.

### Step 7 — Produce Structured Security Test Model

Organize stable IDs, control/objective, surface, actor/role, preconditions, steps, data, expected result, priority, and traceability in the canonical rendering defined below.

---

## Output

The canonical rendering follows `shared/templates/Security-Test.md` and uses a **hybrid + table-oriented document**.

### Mandatory Canonical Representation

The complete executable security inventory MUST be rendered as **one canonical Markdown table under `## Security Tests`**.

- Each executable `SEC-*` MUST occupy one row.
- Do NOT render `### SEC-*` or other section-per-test blocks.
- Do NOT create a separate step table for each security test.
- Ordered steps MUST remain inside the `Test Steps` cell using numbered text separated by `<br>`.
- Clarification-dependent controls without an authoritative oracle MUST remain outside the executable `SEC-*` inventory.

The executable inventory uses these canonical columns:

| SEC Test ID | Control / Objective | Surface | Actor / Role | Preconditions / Setup | Test Steps | Test Data | Expected Result | Priority | Traceability |
|---|---|---|---|---|---|---|---|---|---|

The security table must preserve:

- stable SEC Test ID;
- control or objective;
- surface and actor/role the source places in scope;
- case-specific preconditions/setup;
- ordered executable verification steps;
- test-data references or logical data needs;
- observable secure outcome grounded in the authoritative source;
- priority;
- traceability to requirements, policies, rules, and supporting functional cases where those IDs exist;
- uncertainty without inventing controls or exploit procedures.

---

## Markdown Table Integrity Gate

Before delivery, validate the entire artifact against the canonical representation rules:

- The Security Tests section MUST contain exactly one canonical executable security inventory table.
- The header row, separator row, and every data row MUST contain the same number of cells.
- The security table MUST have exactly the 10 canonical columns in the order shown above.
- Every column boundary MUST be represented by a pipe character.
- Ordered steps may use HTML line breaks inside a cell, but MUST NOT create nested tables or additional security rows.
- Supporting inventory tables MUST also have valid, matching cell counts.
- Correct all malformed tables before delivery.

## Dependencies

| Resource | Purpose |
|---|---|
| `shared/standards/` | Output and documentation conventions |
| `shared/templates/Security-Test.md` | Canonical security test structure and rendering |
| `shared/checklists/Security-Test-Review.md` | Security test quality controls |
| `shared/knowledge/api/Security-Testing.md` | API security-testing concepts and authorized-scope limits |
| `shared/knowledge/api/Authentication.md` | Authentication behavior when the source places it in scope |
| `shared/knowledge/api/Authorization.md` | Authorization behavior when the source places it in scope |
| `shared/knowledge/domain/Security-Compliance.md` | Security and compliance context when relevant |

Project security requirements override generic security knowledge.

---

## Consumers

The output may be consumed by:

- security-focused QA execution within authorized scope;
- `coverage-reviewer` when reviewing security coverage;
- `regression-impact` as existing security coverage evidence;
- workflows that generate or review security coverage.

These are optional feedback paths, not a mandatory circular pipeline.

---

## Limitations

This skill does not:

- rewrite or replace the generic `TC-*` suite;
- invent authentication schemes, roles, encryption, or security headers;
- produce exploit payloads, attack procedures, credential attacks, or unauthorized scanning steps;
- replace professional penetration testing, threat modeling, or infrastructure security assessment;
- authorize testing outside explicit project scope;
- approve release readiness.

---

## Validation

Validate that:

- every executable `SEC-*` traces to an authoritative security control or an explicit recorded gap;
- invented roles, controls, and exploit procedures are absent;
- clarification-dependent controls stay outside executable rows;
- the canonical security table is used;
- reported counts reconcile with unique `SEC-*` IDs.
