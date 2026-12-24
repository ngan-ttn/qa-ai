# Playwright UI runtime adapter

This tool opens a running website, captures a viewport screenshot, and dumps observed DOM/CSS values. It also runs approved UI regression through Playwright Test.

It is a **runtime adapter** for `skills/ui-design-verifier`. It does not own expected results, visual tokens, tolerances, or Pass/Fail decisions. Figma Inspect remains the design oracle. Playwright Test is the deterministic execution engine. Playwright MCP is optional for exploratory interaction and does not replace Playwright Test.

Canonical QA-AI skills and workflows stay vendor-neutral. Another browser driver may replace this adapter when it can open the same viewport and measure the same observed properties.

## Setup

```powershell
powershell -ExecutionPolicy Bypass -File .\setup.ps1
```

This installs the local Playwright package and Chromium. On this Windows environment, setup uses Node `--use-system-ca` so npm can reach the registry through the local certificate store.

## Inspect a running UI

Start the application first. Then capture one viewport:

```powershell
node inspect.mjs --url http://127.0.0.1:8780/?v=1.1.0 --viewport 1280x720 --out ..\..\output\playwright-ui
```

Measure named locators when the verifier already has a runtime selector:

```powershell
node inspect.mjs --url http://127.0.0.1:8780/?v=1.1.0 --viewport 1280x720 --out ..\..\output\playwright-ui --locator "apply=button"
```

Outputs:

- `viewport.png` — screenshot of the requested viewport
- `inspect.json` — observed URL, visible text, locator measurements, and visible-element CSS

## Run approved UI regression

Playwright Test executes an approved `UI-*` suite against an approved baseline:

```powershell
node run-regression.mjs --suite UI-Tests.md --baseline Design-Baseline.md --url http://127.0.0.1:8780/?v=1.1.0 --viewport 1280x720 --out ..\..\output\playwright-ui --overlay overlay.json
```

The overlay supplies runtime locators, properties, and actions. The runner reads `Test Steps` from the approved `UI-*` suite and executes overlay actions. It does not invent selectors from step text. If an action needs a locator and none is supplied, the check is `Blocked`. If the baseline is not `Approved`, every check is `Blocked`. Screenshot comparison is evidence unless the overlay supplies a project visual tolerance.

Overlay actions may be a shared list or a map with `shared` plus per-check `UI-*` lists. Supported types are `click`, `fill`, `press`, `hover`, and `waitFor`.

Outputs include `results.json`, `actual.png`, `console.json`, and `network.json`.

## Runtime limitations

- Playwright Test does not require Playwright MCP. When Playwright MCP is unavailable, exploratory UI operation is blocked and the Test runner still executes supplied locators.
- This adapter does not read Figma. If Figma MCP or another Inspect reader cannot read Inspect, design setup and UI verification stop at `Blocked`.
- Locators and action targets must be supplied in the overlay. Missing locators are `Blocked`. Selectors are not invented from `Test Steps`.
- Screenshot pixel comparison is stored as evidence. Pixel difference becomes Fail only when the overlay supplies a project visual tolerance. The pixel-matching library may use an internal color-distance setting; that setting is not a project Fail threshold.

## Boundaries

- Do not treat measured CSS or copy as the design oracle.
- Do not invent a default visual tolerance in this adapter.
- Do not store passwords in command history or committed artifacts. Pass credentials at runtime only when the project supplied them.
- `output/` is gitignored. Keep project evidence in the project workspace when a verification run is in scope.
