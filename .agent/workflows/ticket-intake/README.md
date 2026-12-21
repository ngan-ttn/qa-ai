# Ticket Intake Workflow

## Purpose

The `ticket-intake` workflow is the entry orchestration for work started from an external ticket link or key (Jira, OpenProject, or equivalent).

It detects ticket type and routes to the correct path:

- **Task / Story / Feature / Improvement** → delegate to `workflows/testcase-generation`
- **Bug / Defect** → delegate to `workflows/bug-verification`

This workflow owns intake and type routing only. It does not redefine the internal logic of `testcase-generation` or `bug-verification`.

---

## When To Use

Use this workflow when:

- the user provides a ticket URL/key and wants QA work driven from that ticket;
- Task/Story/Feature tickets need analysis and test design;
- Bug/Defect tickets need verification routed into `bug-verification`.

Do not use this workflow when:

- requirement material is already local and the user only wants `testcase-generation`;
- a bug ticket is already ingested and the user only wants `bug-verification`;
- the primary goal is coverage review of an existing suite (`testcase-quality-review`);
- the primary goal is regression scope from a confirmed change delta (`regression-analysis`);
- the user only wants report-quality review with no verification or comment update.

---

## Input

### Required Input

- Ticket URL, key, or pasted ticket content.

### Optional Input

- Confirmed ticket type when the tracker field is ambiguous;
- project-id / feature-id for workspace persistence;
- authorization to post comments to the ticket tool;
- environment/build/access needed for bug verification;
- existing workspace baseline artifacts for Task-path reuse.

If the ticket tool is unavailable, continue only from pasted/authoritative content and state the limitation.

---

## Workflow Flow

```text
Ticket link / key / pasted content
        ↓
Fetch + persist/register source
        ↓
Detect issue type
        ├─ Task / Story / Feature / Improvement ──► Path A
        ├─ Bug / Defect ─────────────────────────► Path B
        └─ Ambiguous ──► ask once ──► Path A or Path B
```

### Path A — Task / Story / Feature

```text
Registered ticket/source
        ↓
Delegate to workflows/testcase-generation
  requirement-analyzer
  → business-rule-extractor
  → scenario-generator
  → testcase-generator
        ↓
register_artifact + validators
```

### Path B — Bug / Defect

```text
Registered ticket/source
        ↓
Delegate to workflows/bug-verification
  (confirm-bug or retest-fix;
   PASS / FAIL / Reproduced / Not reproduced / Blocked branches;
   comment evidence)
```

---

## Workflow Steps

### Step 1: Ingest Ticket

Fetch the ticket via the available tool or accept pasted content. Persist under workspace `source/` and register with workspace scripts when a feature workspace is in use.

### Step 2: Detect Type and Route

Classify from the issue type / tracker field. If ambiguous, ask once whether to treat as Task or Bug. Do not run Path A and Path B together by default.

### Step 3A: Task Path — Delegate Test Design

Read and execute `workflows/testcase-generation/README.md` using the registered ticket/source as authoritative input. Do not duplicate that workflow's skill logic here.

Apply source-grounding and assumption-propagation rules. Keep clarification-dependent behavior outside executable `TC-*` rows.

### Step 3B: Bug Path — Delegate Verification

Read and execute `workflows/bug-verification/README.md` using the registered ticket/source as input. Do not duplicate that workflow's PASS/FAIL/Blocked branching here.

Do not generate scenarios/test cases on Path B unless the user also requests Path A work.

### Step 4: Validate Workflow Completion

Confirm the selected path completed its required outputs and that unresolved gaps remain visible rather than fabricated.

---

## Required Skills

| Path | Skill / workflow | Purpose |
|---|---|---|
| A | `workflows/testcase-generation` (delegated) | Analyze ticket requirement and generate BR/SC/TC |
| A | `requirement-analyzer` | Via delegated workflow |
| A | `business-rule-extractor` | Via delegated workflow |
| A | `scenario-generator` | Via delegated workflow |
| A | `testcase-generator` | Via delegated workflow |
| B | `workflows/bug-verification` (delegated) | Confirm/retest bug, branch by outcome, comment evidence |

`risk-analyzer` is not mandatory on Path A unless requested.

---

## Required Resources

| Resource | Purpose |
|---|---|
| `.agent/rules/ticket-to-tests.md` or equivalent ticket routing rule | Intake branching contract |
| `workflows/testcase-generation` | Path A orchestration target |
| `workflows/bug-verification` | Path B orchestration target |
| `shared/templates/` | Path A artifact contracts |
| `shared/standards/Workspace.md` | Workspace source/artifact registration when used |
| Ticket platform tool (Jira MCP / OpenProject / export) | Fetch ticket and support Path B comments |

---

## Output

### Path A

- Structured requirement analysis
- Structured business rule model
- Structured test scenario model
- Structured test case model

### Path B

- Outputs defined by `workflows/bug-verification` (verification record, comment, outcome-branch recommendations)

This workflow does not approve artifacts, close tickets, or invent missing business/defect behavior.

---

## Validation

The workflow is complete when:

### Shared

- ticket content was fetched or pasted with limitations stated;
- ticket type was resolved or explicitly confirmed;
- only the selected path ran by default.

### Path A

- `testcase-generation` completion conditions are satisfied;
- artifacts follow canonical templates and count reconciliation;
- Blocked/clarification-dependent behavior is not presented as executable `TC-*` rows.

### Path B

- `bug-verification` completion conditions are satisfied.
