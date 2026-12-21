# Information Classification

Every material statement in a QA artifact should be classifiable. Do not mix classes silently inside a sentence that reads as confirmed fact.

| Class | Meaning | Allowed use |
|---|---|---|
| **Confirmed** | Directly stated by authoritative project input, or a behavioral implication that cannot be false while that input remains true | Default basis for executable expected results |
| **Derived** | Logical consequence that helps analysis but is not itself a new project obligation | Supporting explanation; promote to Confirmed only if it meets Confirmed criteria |
| **Assumed** | Working premise not established by authoritative input | Analysis aid only; never an executable oracle unless the user explicitly accepts it as project context |
| **Potential** | Plausible risk, impact, or concern without enough evidence to confirm | Risk/discussion; not confirmed dependency or expected result |
| **Unknown** | Missing, conflicting, or inaccessible authoritative information | Open question / Blocked / clarification dependency |

## Enforcement

- Section headings such as `Functional Requirements` or `Dependencies` do not make content Confirmed.
- Implementation mechanisms (counters, persistence, timestamps, services, DB fields, API shapes) remain Unknown unless authoritative context establishes them.
- Label non-confirmed content explicitly when it appears beside confirmed content.
