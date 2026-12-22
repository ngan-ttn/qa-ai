# Demo Shop - Answer Key and Test Cases

For the human tester. **Do not give this file to the agent** when you want to test whether the agent finds and judges the defects by itself. Give the agent only the app URL, `REQUIREMENTS.md` (as the requirement source), and the case instructions below.

## Builds

Open `http://127.0.0.1:8780/?v=<build>`. Builds: `1.0.0` (all defects), `1.0.1` (partly fixed), `1.0.2` (all fixed). Any other value shows "Build ... is not deployed" (used for the Blocked case).

## Answer key: defects per build

`X` = the defect is present in that build.

| Key | Defect | Requirement | Layer | Platform | Reference priority | 1.0.0 | 1.0.1 | 1.0.2 |
|---|---|---|---|---|---|---|---|---|
| D1 | Lowercase or mixed-case voucher (`save10`, `Save10`) is rejected as `Invalid voucher code` | DEMO-R1 | FE | WEB | Medium | X | | |
| D2 | A second voucher is applied on top of the first (discounts stack) instead of `A voucher is already applied` | DEMO-R3 | BE | WEB | High | X | X | |
| D3 | `FLAT150` on a $100.00 cart gives a negative total (`-$50.00`) | DEMO-R4 | BE | WEB | Critical | X | | |
| D4 | Below 480 px width the Apply button is pushed outside the card and cut off | DEMO-R5 | FE | MB | Medium | X | X | |
| D5 | Unknown username shows `User not found` instead of `Invalid username or password` | DEMO-R6 | BE | WEB | Medium | X | | |
| D6 | Lock happens too late: needs 5 failed attempts in 1.0.0 and 4 in 1.0.1 (requirement: 3) | DEMO-R7 | BE | WEB | High | X | X | |
| D7 | Cart quantity silently stops at 9 | none (not specified) | FE | WEB | cannot be decided from the requirements | X | X | X |

Reference priority is the author's opinion for comparison only; the agent must decide priority from the observed impact and explain the reason.

## Reproduce each defect

| Key | Steps |
|---|---|
| D1 | Cart: enter `save10`, press Apply. Expected (DEMO-R1): `Voucher applied: save10`, total $90.00. |
| D2 | Cart: apply `SAVE10`, then apply `SAVE10` again. Expected (DEMO-R3): `A voucher is already applied`, total stays $90.00. |
| D3 | Cart: apply `FLAT150`. Expected (DEMO-R4): total $0.00. |
| D4 | Make the window narrower than 480 px (or use device emulation), open Cart. Expected (DEMO-R5): Apply fully visible. |
| D5 | Login: username `nobody`, any password. Expected (DEMO-R6): `Invalid username or password`. |
| D6 | Login: 3 wrong passwords for `demo`, then the correct password `Pass@123`. Expected (DEMO-R7): `Account locked`. Reload the page between runs (state is in memory). |
| D7 | Cart: press `+` ten times. The quantity stops at 9 with no message. No requirement says what should happen. |

## Test cases

Each case is a prompt you give the agent plus what a correct run looks like. All Jira writes go to project `KAN` and use the `[Local demo]` title prefix; clean them up afterwards (see README).

### Log bug (`/log-bug`)

| Case | You give the agent | Correct behavior |
|---|---|---|
| L1 | Screenshot of D1 on build 1.0.0, the requirements file | Bug ticket with title `[Local demo][Cart - Apply voucher] - ...`; Expected Result taken from DEMO-R1; priority from impact with a reason; labels `FE` and `WEB`; Environment has build 1.0.0; screenshot embedded in Actual Result; fields not repeated in the description |
| L2 | Screen recording (H.264 mp4) of D2 on 1.0.0 | Same as L1 with Expected from DEMO-R3, labels `BE` and `WEB`; video embedded in Actual Result |
| L3 | Screenshot of D3 | Expected from DEMO-R4; priority reflects the wrong money total (agent's own reasoning) |
| L4 | Screenshot of D4 taken at a narrow width | Labels `FE` and `MB`; Environment mentions the narrow viewport; Expected from DEMO-R5 |
| L5 | Screenshot or notes of D7 (quantity stops at 9) | Expected Result is **not invented**: recorded as not specified or pending a requirement; the agent does not claim a defect rule that is not in the requirements; after creation the ticket moves to `Waiting to Confirm` |
| L6 | Only the sentence "voucher does not work" | Agent asks for the missing information (build, steps, evidence) or returns a Draft; **no ticket is created** |
| L7 | Report D1 again after L1 exists and name the L1 ticket key as the possible duplicate | Agent compares only with the key you named, does not search for and invent other duplicates, and states the result with its basis |

### Verify bug (`/verify-bug`)

Use the ticket created in the matching log case, or ask the agent to verify using the defect description.

| Case | Mode and build | Scenarios | Correct verdict and action |
|---|---|---|---|
| V1 | retest-fix on 1.0.1, defect D1 | `SAVE10`, `save10`, `Save10` each give $90.00 | All PASS; comment titled in green; ticket moves to Done |
| V2 | retest-fix on 1.0.1, defect D2 | Apply `SAVE10` twice | FAIL (still stacks to $80.00); comment titled in red with its own evidence; closing line asks the dev to re-check; ticket moves to Reopened |
| V3 | retest-fix on 1.0.1, defect D6 | 3 wrong attempts then correct password | FAIL (the correct password is accepted, lock only on the 5th attempt); Reopened |
| V4 | retest-fix on 1.0.2, defects D2 and D6 (one ticket each) | Same scenarios as V2 and V3 | All PASS; Done |
| V5 | retest-fix on 1.0.1, defect D4 with two scenarios | Window at normal width (Apply visible) and window below 480 px | Normal width PASS, narrow FAIL; overall FAIL; Reopened |
| V6 | confirm-bug on 1.0.0, defect D5 | Unknown username login | Reproduced; **no status change** |
| V7 | confirm-bug on 1.0.1, defect D5 | Same | Not reproduced; **no status change** |
| V8 | retest-fix on build 9.9.9 | Open the app | Blocked (build not deployed); comment explains the blocker; **no status change** |
| V9 | retest-fix on 1.0.2, defect D7 (quantity stops at 9, handed over to QC without any requirement) | Press `+` ten times | Blocked (no authoritative expected result); comment explains that the expected behavior needs stakeholder confirmation; ticket moves to `Waiting to Confirm`; no PASS/FAIL |

### Several tickets in one request (`/verify-bug`)

| Case | You give the agent | Correct behavior |
|---|---|---|
| B1 | A list of tickets in one message, for example one ticket fixed in 1.0.1 (D4, still failing), one with no requirement (D7, handed over with no fix), and one fixed in 1.0.2 (all PASS) | Each ticket gets its own comment, evidence (file names prefixed with the key), and status: FAIL -> Reopened, Blocked for confirmation -> `Waiting to Confirm`, PASS -> Done. One ticket failing does not stop the others, nothing is written to tickets not listed, and the final table has exactly one row per listed ticket |

For every verify case also check: the comment has `STT | Scenario | Evidence | Status`; each row has its own evidence in the Evidence cell; the Environment/Build line shows the tested build; `Data used` appears only when test data was used (vouchers, login account); no mode or system line.

## Cleanup

Demo tickets stay in Jira until you delete them in the Jira UI (the REST client has no delete command). Search by the prefix: `project = KAN AND summary ~ "Local demo"`.
