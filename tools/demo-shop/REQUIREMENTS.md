# Demo Shop - Requirements (demo source of truth)

This file is the **authoritative requirement source for the Demo Shop only**. Agents may take an Expected Result from here when logging or verifying a Demo Shop bug. Anything that is not written here is not specified: do not invent an expected result for it.

Product: Demo Shop (local demo, fake data). Screens: Cart, Login.

## Cart

| ID | Requirement |
|---|---|
| DEMO-R1 | Voucher codes are case-insensitive. `SAVE10`, `save10`, and `Save10` are the same voucher. |
| DEMO-R2 | Valid vouchers: `SAVE10` gives 10% off the subtotal; `FLAT150` gives $150.00 off. A successful apply shows `Voucher applied: <code>`; an unknown code shows `Invalid voucher code`. |
| DEMO-R3 | Only one voucher can be applied per order. Applying a second voucher (the same or a different one) shows `A voucher is already applied` and leaves the total unchanged. |
| DEMO-R4 | The order total is never below $0.00. |
| DEMO-R5 | On screens narrower than 480 px the Apply button stays fully visible and clickable. |

## Login

Demo account (fake test data): username `demo`, password `Pass@123`.

| ID | Requirement |
|---|---|
| DEMO-R6 | A failed login shows the same message, `Invalid username or password`, whether the username is unknown or the password is wrong. |
| DEMO-R7 | After 3 consecutive failed attempts for the account, the account is locked: the next attempt, even with the correct password, shows `Account locked`. A successful login resets the failed-attempt count. |

## Not specified

The requirements say nothing about the cart quantity controls (for example a maximum quantity) or about how long an account stays locked. Observations in these areas have **no authoritative expected result**.
