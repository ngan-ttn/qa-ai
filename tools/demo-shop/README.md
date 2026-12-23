# Demo Shop

A small local web app with **seeded bugs and three builds**, used to run the `/log-bug` and `/verify-bug` flows end to end without a real project.

- App: `app/index.html` (plain HTML and JavaScript, no dependencies, fake data only).
- Requirement source: `REQUIREMENTS.md` (the only source an agent may take Expected Results from).
- `REQUIREMENTS-FULL.md`: full requirement document in Vietnamese (screens, fields, messages, traceability, open questions). It adds no new requirement; open questions have no Expected Result until answered and moved into `REQUIREMENTS.md`.
- Answer key and test cases: `SCENARIOS.md` (for the human tester, do not give it to the agent).

## Run

```powershell
powershell -ExecutionPolicy Bypass -File .\start_demo.ps1
```

Then open `http://127.0.0.1:8780/?v=1.0.0`. Use `?v=1.0.1`, `?v=1.0.2`, and `?v=1.1.0` for the later builds. On builds 1.0.x, reload the page to reset the in-memory state (applied vouchers, failed login count); build 1.1.0 keeps its state after a reload (see below). The server must be running, otherwise the browser shows a connection error.

## Builds

| Build | Meaning |
|---|---|
| 1.0.0 | All seeded defects present |
| 1.0.1 | Some fixed, some still failing, one only partly fixed |
| 1.0.2 | All fixed |
| 1.1.0 | Built to match the Demo requirement `REV-004` (`workspace/projects/Demo/Requirement/REQUIREMENTS.md`), no seeded defects. Use it to run the KAN-9, KAN-15, and KAN-16 test cases |
| anything else | "Build not deployed": use it for the Blocked case |

### Build 1.1.0

- Open `http://127.0.0.1:8780/?v=1.1.0`.
- State is kept after a reload (quantity, applied voucher, failed-attempt count, lock; DEMO-R17, DEMO-R28). To get a fresh session clear the site data in the browser; a private window is not a reliable reset.
- Lock duration is 5 hours (DEMO-R14), counted from the third failed attempt (DEMO-R25). For fast tests add `&lockMinutes=5` (any positive number of minutes). The build label then shows the duration, for example `build 1.1.0 (lock 5 min)`. This parameter is a test-environment hook, not a product requirement; the stakeholder only said the duration is changed in the backend (DEMO-Q30 is open).
- The login success message `Đăng nhập thành công` is shown at the top of the Cart screen after the redirect.
- Not specified in the requirement, so the build makes a neutral choice and test cases do not assert it: after an empty `Apply` removes an applied voucher it shows no message and recalculates the amounts (DEMO-Q32). Only one product exists, so DEMO-R21 and DEMO-R31 cannot be tested (DEMO-Q31).

## Record test results (for the QC dashboard)

The results live in the test case file named after the FRS (for KAN-16, `KAN-16.md`), in the append-only `## Execution History` table (date as `mm/dd/yyyy`), so every run is kept. The dashboard reads the workbook with the same stem, which shows the latest result of each case. After running test cases, record them with:

```powershell
python scripts/export/record_execution.py workspace/projects/Demo/TestCase/KAN-16/KAN-16.md results.json --environment "Chrome 159, build 1.1.0" --date 12/22/2026
```

`results.json` is a JSON array of `{"id": "TC-001", "status": "PASS", "note": "what was observed", "bug_id": "optional"}`. The script adds rows to the Markdown file and exports the workbook next to it again. Do not type results into the workbook: the next export replaces them.

## Use with the agent

1. Start the app and open a build in the browser (or the agent drives it).
2. Pick a case from `SCENARIOS.md` and give the agent its inputs (screenshot, video, or the build to verify) and `REQUIREMENTS.md`.
3. Compare the agent result with the "Correct behavior" column.
4. Jira writes go to project `KAN` with the `[Local demo]` title prefix; delete the demo tickets in the Jira UI afterwards.
