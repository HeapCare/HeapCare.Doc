# HeapCare 40-Module Execution Journal

This journal records repository-backed execution checkpoints. The feature register remains the authoritative module inventory; a module is not treated as complete unless its data/API/auth/UI/audit/test/negative/cross-scope/browser and approval evidence is present.

## Checkpoint — 2026-12-21

### Baseline

- Register validation: `python3 tools/validate_feature_register.py` passed.
- Current register inventory: 40 modules, 109 atomic rows; 13 Partial, 25 Planned, 2 Deferred/optional.
- Repositories inspected: all 11 HeapCare repositories are present and remote state was fetched.
- Master issue: [#268](https://github.com/HeapCare/HeapCare.Doc/issues/268) requires a current checkpoint update; its historical body is retained.

### M14 — Pharmacy handoff / pharmacist workspace

- API foundation is merged in API PR #235 (`7bcb7b28ce75108e32df4f351da642f3f34c976e`), including acknowledgement/rejection behavior and permission policy.
- Web PR [#351](https://github.com/HeapCare/HeapCare.Web/pull/351) merged squash-only at `c324bea651f8db55ee7dc4c9f9c9efe17edb25f3` from `feat/hc-m14-002-pharmacist-workspace` at `2aa30e6cfd5edbfe9cb799fb4c7c4251ceb61627`.
- Slice delivered: hospital-scoped visibility, `pharmacy.prescription.read` gating, `pharmacy.prescription.manage` action gating, trimmed required rejection reason, and explicit no-dispensing/no-stock/no-MAR boundary.
- Local evidence: focused pharmacy/API tests 72 passed; full Web suite 55 files/600 tests passed in the sidecar run; contrast checks and production build passed.
- Exact gates passed: Web CI run [#50731448152](https://github.com/HeapCare/HeapCare.Web/actions/runs/50731448152) and CodeQL run [#50731448146](https://github.com/HeapCare/HeapCare.Web/actions/runs/50731448146). Cross-hospital real-Keycloak/browser evidence remains required for broader acceptance.

### M20 — Procurement requisition draft workspace

- API PR #236 is merged at `edf17db08a36a0e17b5cde975ea2ea908c9dd327` with hospital-scoped create/list/submit/cancel routes, permission policy, audit middleware coverage, and integration evidence.
- Web PR [#352](https://github.com/HeapCare/HeapCare.Web/pull/352) merged squash-only at `35c4a0bc5bc2c2accc16c79133c247749fb1da6e` from `feature/m20-requisition-workspace` at `cd8ace8be0d11f87575d870331e53845a89d8f58`.
- Slice delivered: hospital-scoped list/status filter/pagination, 1–50 line draft creation with client validation, submit, reason-required cancellation, read/manage gating, responsive workspace route, and explicit quotation/PO/receiving/payment/stock boundary.
- Local evidence: focused M20/vendor regression 2 files/10 tests passed; TypeScript/Vite production build passed.
- Full local `npm test` reached 54/55 files and 598/599 tests; the remaining failure is the existing 5-second invitation-pagination timeout in `TenantMembershipManagement.test.tsx`. That file passes in isolation with 31/31 tests, so this is recorded as a suite-level flake rather than M20 evidence.
- Exact gates passed: Web CI run [#50731505299](https://github.com/HeapCare/HeapCare.Web/actions/runs/50731505299) and CodeQL run [#50731505280](https://github.com/HeapCare/HeapCare.Web/actions/runs/50731505280). Cross-hospital real-Keycloak/browser evidence remains required for broader acceptance.

### M37 — Backup/restore verifier

- The sidecar commit `5faed97079fe2dcbbae53812d1cb72ddfcb3bda3` was reviewed and is a duplicate of already-merged Database PR #9 (`7077c4cf071c187babe134ea09680e75b2c48019`); no duplicate PR was opened.
- Existing Docker integration remains unavailable locally because the Docker daemon is not running.

### Dependency PR review

- All 24 open organization PRs were reviewed; all are Dependabot-only.
- Classification: 1 safe green candidate (Observability #15), 7 major/risky but green candidates, and 16 blocked by mergeability or acceptance failures.
- No dependency PR was merged. Local #154–#157 remain blocked by the red Chromium/full-stack acceptance job; API/Web `mergeable=false` PRs require rebase/recreation; Web Vite/plugin-react need coordinated major-upgrade handling.

### Next execution tasks

1. Open the Doc evidence update for review/merge after register validation and master-issue reconciliation.
2. Capture post-merge Web mainline replay evidence for M14 and M20 when available.
3. Add real-Keycloak/browser cross-hospital acceptance for the new M14/M20 workspaces before treating the slices as broader acceptance-ready.
4. Update master issue #268 with this checkpoint while preserving historical context.
5. Continue the next safe vertical slice only after the clinical, privacy, legal, commercial, and production approval gates remain explicit.
