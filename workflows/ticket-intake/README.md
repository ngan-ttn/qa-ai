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
- the primary goal is end-to-end journey coverage (`e2e-test-generation`);
- the primary goal is post-release smoke subset selection (`smoke-test-selection`);
- the primary goal is acceptance evidence packaging (`acceptance-evidence-packaging`);
- the primary goal is performance-test design (`performance-test-generation`);
- the primary goal is security-test design (`security-test-generation`);
- the primary goal is DB/SQL validation design (`sql-validation-generation`);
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
  → requirement review gate (Requirement-Review checklist;
    ticket vs project requirement source; blocking findings go to the user)
  → business-rule-extractor
  → scenario-generator
  → testcase-generator
        ↓
register_artifact + validators
        ↓
(optional, only when test cases were generated and the user authorizes)
Create the "Create Testcase" subtask under the ticket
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

The delegated workflow runs a review gate (`testcase-generation` Step 1.1) on the requirement analysis before any rule, scenario, or test case is generated. When the ticket and a project requirement document are both supplied, pass both so the gate can report differences between them. Do not skip the gate or generate test design while a blocking finding is open without the user's decision.

### Step 3A.1: Create Testcase Subtask (Path A, optional)

Run only after `testcase-generation` has finished and the generated test case file contains executable `TC-*` rows. The file is named after the FRS (`shared/templates/TestCase.md`, File Name). Not every Task needs test cases, so never create the subtask before generation or for a ticket that produced no test cases.

- Create exactly one subtask named `Create Testcase` under the source ticket, with the same priority as the parent.
- Create it only when the user authorizes the Jira write. Without authorization, show the dry run and stop.
- Before creating, check that the parent has no existing subtask named `Create Testcase`; do not create a duplicate (with `jira.py`: `search "parent = <KEY>"`).
- The description contains only the generated test case file as an attached file (Markdown format for now). Do not add other text, counts, or behavior to the description.
- Create it with the ticket tool. With `tools/jira-client/jira.py`: `create --type Subtask --parent <KEY> --title "Create Testcase" --priority <priority> --platform <WEB|MB> --attach <path to the generated file> --body-file <file>`, where the body file holds a single markdown link whose text and `attachment:` target are that file's name. Run the dry run first and add `--yes` only after authorization.
- Once the test case file is in the subtask (description and attachment), move the subtask to `In Progress` (`jira.py transition <SUBTASK-KEY> --to "In Progress" --yes`). Change only the subtask; do not change the parent ticket's status.
- If no ticket tool is available, give the user the dry-run content instead and state the limitation.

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
- Optional: one `Create Testcase` subtask under the ticket (only after test cases exist and with user authorization)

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

- `testcase-generation` completion conditions are satisfied, including the requirement review gate (Step 1.1) and its reported result;
- artifacts follow canonical templates and count reconciliation;
- Blocked/clarification-dependent behavior is not presented as executable `TC-*` rows;
- if a `Create Testcase` subtask was created, it is unique under the parent and the attached file is the current generated test case file and the subtask is `In Progress`.

### Path B

- `bug-verification` completion conditions are satisfied.
