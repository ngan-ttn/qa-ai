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

Then open `http://127.0.0.1:8780/?v=1.0.0`. Use `?v=1.0.1` and `?v=1.0.2` for the later builds. Reload the page to reset the in-memory state (applied vouchers, failed login count).

## Builds

| Build | Meaning |
|---|---|
| 1.0.0 | All seeded defects present |
| 1.0.1 | Some fixed, some still failing, one only partly fixed |
| 1.0.2 | All fixed |
| anything else | "Build not deployed": use it for the Blocked case |

## Use with the agent

1. Start the app and open a build in the browser (or the agent drives it).
2. Pick a case from `SCENARIOS.md` and give the agent its inputs (screenshot, video, or the build to verify) and `REQUIREMENTS.md`.
3. Compare the agent result with the "Correct behavior" column.
4. Jira writes go to project `KAN` with the `[Local demo]` title prefix; delete the demo tickets in the Jira UI afterwards.
