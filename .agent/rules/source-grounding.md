# Source-Grounding Enforcement

Applies to requirement understanding and every downstream QA artifact.

## Confirmed vs Non-Confirmed

- Classify an item as **Confirmed** only when the authoritative project input directly states it, or when it is a behavioral implication that cannot be false while the stated requirement remains true.
- When Figma or another design source is supplied, visible UI structure, copy, designed states, layout, and stated visual tokens such as font size and color may be Confirmed from that design source. Figma does not by itself confirm backend rules, thresholds, persistence, or other non-visual mechanisms.
- Do not treat an implementation mechanism as a necessary implication. A threshold may require the product to determine whether the threshold is reached, but it does not confirm a counter, persistence strategy, per-account tracking, timestamp, module, service, database field, or other mechanism.
- Do not promote a plausible inference into a functional requirement, dependency, business rule, expected result, or system fact merely because it would be a common implementation.
- Keep derived observations and assumptions explicitly separate from confirmed requirements; include them only when they materially help the requested artifact.
- Implementation mechanisms such as counters, persistence/storage, timestamps, database fields, services/modules, server-side enforcement, API behavior, and architectural dependencies remain unknown unless authoritative project context establishes them.
- A stated duration or threshold does not authorize inventing an unspecified post-condition or mechanism.
- When the source is minimal, prefer an explicit gap or clarification question over completing an assumed system model.
- Section headings do not weaken traceability: content under `Functional Requirements`, `Dependencies`, `Business Rules`, or equivalent sections must still be individually source-grounded or explicitly classified as non-confirmed.
- Before delivery, re-check every statement presented as confirmed/required against the authoritative input and downgrade or remove unsupported statements.
- Use `information-classification.md` for Confirmed / Derived / Assumed / Potential / Unknown vocabulary.
- Do not invent project-specific risk probabilities, monetary loss, penalties, scoring thresholds, or quantitative scales when no authoritative scoring model exists. Prefer supported qualitative levels or `Not Rated`.
