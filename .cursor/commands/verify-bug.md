Verify or retest a Bug/Defect like normal QC through `workflows/bug-verification`.

1. Read `workflows/bug-verification/README.md`.
2. Fetch the bug ticket and persist/register source when using a workspace.
3. Resolve mode: `confirm-bug` or `retest-fix` (ask once if unclear).
4. Optionally run `skills/bug-report-reviewer` only as a report-quality gate.
5. Prepare the QC plan: system entry, environment/build, account, data, steps, expected, scenarios to execute.
6. Execute hands-on on the real system:
   - open the system;
   - set preconditions;
   - input/prepare data as needed (record exact values used);
   - follow bug steps;
   - compare observed vs expected;
   - capture screenshot and/or video evidence.
7. Classify one outcome (`PASS`/`FAIL`/`Blocked` or `Reproduced`/`Not reproduced`/`Blocked`).
8. For PASS/FAIL (and Reproduced/Not reproduced): post a ticket comment including scenarios executed, data used, expected vs observed, and image/video evidence.
9. Do **not** invent evidence or root cause. Do **not** change status unless the user asks.
