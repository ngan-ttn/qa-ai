# UI Project Profile

## Purpose

This template records the project-specific inputs required to adapt the canonical UI design-verification architecture.

A new project fills this profile. It does not redefine skills, workflows, or oracle rules.

---

## When to Use

Use this template when:

- a project has Figma and Inspect can be read;
- UI verification needs a stable Figma URL, website URL, screen ID, viewport, frame scope, and environment;
- a later run should reuse the same project inputs.

---

## Canonical Output Format

The profile is section-based, with one project-input table.

Do not store passwords, tokens, or other secrets in this artifact. Record only an account reference.

---

## File Name

The canonical profile is named `UI-Project-Profile.md`.

---

## Template Structure

```text
# UI Project Profile

## Project Identity

## Required Inputs

## Frame Scope

## Optional Inputs

## Inspect Access

## Open Questions
```

---

## Required Inputs Table

| Field | Value | Classification | Traceability |
|---|---|---|---|
| Project ID | <project-id> | Confirmed | user / workspace |
| Figma URL | <figma file or frame URL> | Confirmed | project design source |
| Inspect Access | Readable / Blocked | Confirmed | runtime inspect check |
| Website URL | <application URL> | Confirmed | project environment |
| Viewport | <width x height or Unknown> | Confirmed / Unknown | Figma frame or user |
| Frame Scope | <one frame by default> | Confirmed | user / Figma |
| Screen ID | <screen or frame id> | Confirmed | user / Figma |
| Environment | <environment name or URL context> | Confirmed | project environment |

### Rules

1. Figma URL and Website URL are required for the standard path.
2. Inspect Access MUST be recorded as `Readable` or `Blocked`.
3. If Inspect Access is `Blocked` on a project that has Figma, verification MUST stop at `Blocked` rather than sampling the application.
4. Default Frame Scope is one named frame unless the user expands it.
5. Screen ID identifies the in-scope screen. When the project supplies only a frame name, Screen ID MAY equal Frame Scope.
6. Environment records the execution environment name or context. It MUST NOT contain secrets.
7. Secrets MUST NOT appear in Value cells.

---

## Optional Inputs

Record only values the project actually supplied:

- node ID;
- account reference;
- requirement source;
- existing `UI-*` inventory path;
- visual tolerance;
- evidence-pack requirement.

Do not invent a default tolerance.

---

## Inspect Access

State how Figma Inspect was confirmed readable, and how the running UI will be inspected. Tool names are runtime notes. They do not change the oracle.

---

## Related Templates

- `Design-Inventory.md`
- `Design-Baseline.md`
- `UI-Verification-Report.md`
