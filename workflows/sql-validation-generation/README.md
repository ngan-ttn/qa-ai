# SQL Validation Generation Workflow

## Purpose

The `sql-validation-generation` workflow coordinates database/SQL validation design from a stated persistence assertion plus sufficient data context.

It orchestrates `skills/sql-validation`. Generic feature-level scenarios and test cases remain owned by `testcase-generation`. This workflow does not execute SQL, invent schema, mutate data, or replace API, UI, or generic testcase ownership.

---

## When To Use

Use this workflow when:

- a requirement, test case, or project source states a persistence or data-integrity outcome;
- the user asks for DB tests or SQL validation;
- existing functional coverage does not verify a stated stored result.

Do not use it to design schemas, invent tables, execute mutating SQL, or generate only isolated functional cases.

---

## Input

### Required Input

The workflow requires:

1. a QA validation objective with a stated persistence or data outcome, or an explicit finding that no database assertion is stated; and
2. enough data context to identify the assertion, even if exact schema is still missing.

If no database assertion can be established, the workflow must stop short of executable SQL rows and surface the missing persistence or schema information.

### Optional Input

Supporting context may include:

- Structured Requirement Analysis;
- Structured Business Rule Model;
- Structured Test Case Model;
- Structured API Test Model;
- schema, fixture, or database contract;
- existing SQL validations.

---

## Workflow Flow

```text
QA Assertion + Data Context
        ↓
Establish Database Scope
        ↓
Reuse or Produce Upstream Analysis When Needed
        ↓
SQL Validation Generation
        ↓
Structured SQL Validation Model
```

---

## Workflow Steps

### Step 1: Validate Database Input

Confirm the persistence assertion and available schema context. Record missing mappings explicitly. Do not invent tables to keep the workflow moving.

### Step 2: Establish Database Scope

Reuse a valid Requirement Analysis when it already exists. When it does not exist, execute `skills/requirement-analyzer` only as needed to preserve source-grounded persistence statements.

### Step 3: Generate SQL Validations

Execute `skills/sql-validation`. Keep generic `TC-*` ownership unchanged. Keep clarification-dependent mappings outside executable `SQL-*` rows. Prefer read-only checks.

The user-facing executable inventory MUST be rendered as **one canonical Markdown table under `## SQL Validations`** as defined in `shared/templates/SQL-Validation.md`.

### Step 4: Validate Workflow Output

Validate that the assertion is explicit, every executable `SQL-*` traces to a stated persistence outcome, invented schema is absent, queries are read-only by default, the canonical table is used, and reported counts reconcile with unique IDs.

---

## Required Skills

| Skill | Purpose |
|---|---|
| `skills/sql-validation` | Transform a QA persistence assertion into a structured SQL validation model |

Conditional skills: execute `requirement-analyzer` when structured upstream analysis is not already available.

---

## Required Resources

| Resource | Purpose |
|---|---|
| `shared/standards/` | Artifact and output conventions |
| `shared/templates/SQL-Validation.md` | SQL structure and canonical table rendering |
| `shared/checklists/SQL-Validation-Review.md` | SQL validation quality controls |
| `shared/knowledge/database/` | Database testing and integrity knowledge |

---

## Output

The workflow produces a Structured SQL Validation Model:

- SQL validations — canonical hybrid + table-oriented output with one executable SQL inventory table under `## SQL Validations`

The workflow does not execute SQL or approve release readiness.

---

## Validation

The workflow is complete when:

- the persistence assertion is explicit;
- executable checks are traceable to stated data outcomes;
- unsupported schema remains a placeholder or open question;
- clarification-dependent mappings stay outside executable rows;
- canonical SQL table rendering is used;
- reported counts reconcile with unique `SQL-*` IDs;
- output satisfies `sql-validation` and `shared/templates/SQL-Validation.md`.
