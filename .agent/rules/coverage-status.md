# Coverage Status Semantics

When reviewing coverage, use only these sufficiency statuses for authoritative obligations:

| Status | Meaning |
|---|---|
| **Covered** | Confirmed obligation is represented with enough objective/outcome precision for the artifact's abstraction level |
| **Weakly Covered** | Coverage exists, but precision or decomposition should improve; remediation refines existing coverage |
| **Gap** | Confirmed, testable obligation has no adequate coverage now |
| **Blocked** | Authoritative coverage cannot be established because behavior, source, dependency, or executable oracle is unresolved or inaccessible |

## Distinctions

- A requirement is **not Covered** merely because its wording appears somewhere inside a broad scenario or testcase.
- `Weakly Covered` is not `Gap`.
- `Gap` is reserved for confirmed behavior that should be coverable now.
- Clarification-dependent or inaccessible behavior is `Blocked`, not `Gap`, when no authoritative executable oracle exists.
- `Blocked` does not mean product failure or test-design failure; it marks an upstream information dependency.
- Do not downgrade `Blocked` into `Gap` simply because no executable test exists.
- When a requirement and Figma/design disagree, list the gap in the review. Do not silently choose one source; QC verifies against both documents. The conflicting item is `Blocked` for verification until the sources are aligned or the stakeholder confirms which document is current.

Additional labels such as `Duplicate`, `Inconsistent`, or `Not Applicable` may be used for maintenance findings, but they do not replace the four statuses above.
