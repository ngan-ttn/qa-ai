# Baseline-Preserving Incremental Regeneration

Applies when Change Intelligence or the user requests `Regenerate` for an artifact that already has a prior canonical revision.

## Fresh vs Incremental

```text
Fresh / full generation
    target source only

Incremental regeneration
    target source
    + prior canonical artifact baseline
    + supported change / impact evidence
```

If a known prior canonical baseline cannot be retrieved, incremental regeneration is `Blocked`. Do **not** silently regenerate from the target requirement alone and describe that result as incremental regeneration. Do not substitute nearby examples, memory, or artifacts from another run.

## Required Active Inputs

1. authoritative target-revision requirement / upstream artifact;
2. prior canonical version of each artifact being regenerated;
3. applicable change-set and impact / incremental-plan evidence.

## Identity Preservation

For record-oriented artifacts (`BR-*`, `SC-*`, clarification-dependent scenario IDs, `TC-*`):

1. Preserve stable IDs for semantically unchanged records.
2. Modify existing records in place when the supported change affects content but not semantic identity.
3. Add records only for genuinely new supported behavior / coverage.
4. Remove records only when the authoritative change removes the obligation / coverage, or when an explicit correction rationale is documented.
5. Do not renumber surviving IDs merely to close gaps.
6. Do not restructure unresolved behavior into a different candidate inventory unless evidence or explicit correction justifies the change.
7. Keep no-fabrication and clarification-propagation rules unchanged.

## Required Reconciliation

Each changed record-oriented artifact must report:

- Preserved IDs
- Modified IDs
- Added IDs
- Removed IDs + rationale

A changed aggregate count is allowed only when the item-level reconciliation explains it.
