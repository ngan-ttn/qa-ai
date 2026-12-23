Generate security tests through the canonical QA-AI `security-test-generation` workflow.

1. Read `workflows/security-test-generation/README.md`.
2. Read `skills/security-test-generator/README.md` and `shared/templates/Security-Test.md`.
3. Require an authoritative security control. Do not invent roles, authentication schemes, or encryption rules.
4. Reuse existing Requirement Analysis, Business Rules, and Test Cases when they remain valid.
5. Keep generic `TC-*` ownership in `testcase-generator`. Security rows must add a security oracle.
6. Follow `shared/templates/Security-Test.md` exactly: the executable `SEC-*` inventory MUST be one canonical Markdown table under `## Security Tests`.
7. Keep clarification-dependent controls without an authoritative oracle outside executable `SEC-*` rows.
8. Do not write exploit payloads, credential-attack procedures, or unauthorized scanning instructions.
9. Reconcile all reported security counts against actual unique IDs/rows before delivery.
10. Run applicable validators when repository artifacts are written or changed.
