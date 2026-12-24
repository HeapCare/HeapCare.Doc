# HeapCare 40-Module Execution Journal


> **Pre-commercial Product Owner baseline (2026-12-23):** HeapCare is currently a standalone software product with no registered legal entity, GSTIN, or hospital partner. Product-level engineering defaults are recorded separately from external approvals. See the [Pre-Commercial Governance Baseline](../product/governance/pre-commercial-governance-baseline-2026-12-23.md) and [Pre-Commercial Approval & Evidence Register](pre-commercial-approval-evidence-register-2026-12-23.md). Do not interpret Product Owner decisions as hospital, legal, clinical, licensing, tax, independent security, or accessibility approval.

This journal records repository-backed execution checkpoints. The feature register remains the authoritative module inventory; a module is not treated as complete unless its data/API/auth/UI/audit/test/negative/cross-scope/browser and approval evidence is present.

## Checkpoint — 2026-12-22 (Wave 1 Complete)

### Wave 1 Merged Deliverables

- **M14 Pharmacy Complete**:
  - `HeapCare.Api` PR `#237` merged to `main` (`9137e4d`) — prescription dispensing (full/partial), interventions, substitutions, batch/expiry inventory, FEFO allocation, returns/reversals, wastage, batch recall.
  - `HeapCare.Web` PR `#353` merged to `main` (`7e76b41`) — `PharmacyWorkspace.tsx`, `workspaceRoutes.ts` (`"pharmacy"`), `App.tsx`, `heapcare.ts`.
- **M20 Procurement & Inventory Complete**:
  - `HeapCare.Api` PR `#238` merged to `main` (`740ec52`) — requisition approval, quotations/comparison, POs w/ maker-checker, GRNs/inspection, stock ledger, transfers, adjustments, write-offs, valuation.
  - `HeapCare.Web` PR `#354` merged to `main` (`f4af60b`) — `ProcurementCompleteTabs.tsx`, `ProcurementRequisitionWorkspace.tsx`.
- **M17 Billing & Revenue Cycle Complete**:
  - `HeapCare.Api` PR `#239` merged to `main` (`566f204`) — OPD/IPD charge capture, patient deposits, multi-invoice payment allocation, maker-checker refunds/credit notes, shift reconciliation, department summary, billing identity minimization preserved.
  - `HeapCare.Web` PR `#355` merged to `main` (`796d823`) — `BillingRevenueCyclePanels.tsx`, `BillingWorkspace.tsx`.
- **M06 IPD / M08 Patient Chart / M09 Nursing & MAR**:
  - `HeapCare.Api` PR `#240` merged to `main` (`da093d9`) — admission cancel/discharge, 6-state Bed operational lifecycle + ward occupancy + blocked-bed override audit, longitudinal chart (allergies, narrative problems w/ ADR-022 gate notice, med history), nursing census/assessments/care plans/tasks/flowsheets/SBAR handovers/MAR w/ mandatory `IdentityConfirmed`.
  - `HeapCare.Web` PR `#356` merged to `main` (`687a5dd`) — `BedOperationalBoardPanel.tsx`, `PatientChartLongitudinalPanel.tsx`, `NursingMarWorkspace.tsx`.
- **Shared Infrastructure (M36 / M37 / ApiClient / Caching)**:
  - `HeapCare.Observability` PR `#19` merged to `main` (`195f307`) — `HeapCareSloMetrics`, `ObservabilityRedactor`, `HealthDiagnosticsBuilder`, `TraceActivityHelper` (`21/21` unit tests).
  - `HeapCare.Database` PR `#10` merged to `main` (`6cfde20`) — `backup-encrypted.sh` (AES-256-CBC + HMAC-SHA256 Encrypt-then-MAC), `pitr-rehearsal.sh`, `dr-rpo-rto-runbook.md`.
  - `HeapCare.ApiClient` PR `#7` merged to `main` (`49e63c5`) — `IdempotencyKeyHandler`, `PagedResponse<T>` (`32/32` unit tests).
  - `HeapCare.Caching` PR `#8` merged to `main` (`870ed74`) — `TenantHospitalCacheKeyBuilder` (`15/15` unit tests).

- **Wave 1 Real-Keycloak Full-Stack Acceptance (`HeapCare.Local`)**:
  - Run [#51000715988](https://github.com/HeapCare/HeapCare.Local/actions/runs/51000715988) passed (`validate` + `Full nine-service Docker stack and API telemetry verification`) against `main` of `HeapCare.Api`, `HeapCare.Web`, and `HeapCare.Observability`.

### Wave 2, Wave 3, Wave 4 & Site Deliverables (2026-12-22)

- **Wave 2A (`M01/M02/M31/M32 + M21`)**:
  - `HeapCare.Api` PR `#241` merged (`3db184b`) — entitlements w/ M22/M23/M38/M39 gate lock, break-glass, non-self access reviews, privacy consent & DSR, asset PM work orders, calibration & utility inspections (`14/14` integration + `40/40` unit tests).
  - `HeapCare.Web` PR `#357` merged (`0ebeaba`) — `GovernanceAndFacilityOpsWorkspace.tsx` (`8/8` CI green).
- **Wave 2B (`M07/M10/M11/M12/M13/M15/M16`)**:
  - `HeapCare.Api` PR `#242` merged (`47f4161`) — LIS, RIS/PACS, Blood Bank crossmatch-before-issue, ED triage, OT WHO checklist gate, ICU flowsheets, Specialty sessions (`13/13` integration + `40/40` unit tests).
  - `HeapCare.Web` PR `#358` merged (`7989b89`) — `DiagnosticsAcuteWorkspace.tsx` (`8/8` CI green).
- **Wave 3 (`M18/M19/M26/M27/M28/M29/M33/M34/M35`)**:
  - `HeapCare.Api` PR `#243` merged (`31419e2`) — Insurance/TPA, balanced GL journals, NABH quality, safety/CSSD, MLC/legal hold, live KPIs, SLA rules, auto-versioned templates, subscriptions (`13/13` integration + `40/40` unit tests).
  - `HeapCare.Web` PR `#359` merged (`f35ae86`) — `Wave3OperationsWorkspace.tsx` (`8/8` CI green).
- **Wave 4 (`M03/M04/M24/M25/M30` + Gated `M22/M23/M38/M39` + `HeapCare.Site`)**:
  - `HeapCare.Site` PR `#19` merged (`c4a3832`) — `Features.razor` synced with 40-module catalogue.
  - `HeapCare.Api` Wave 4 PR (`feat/w4-ecosystem-interoperability-gated`) — MPI two-person merge review, waitlist, consent-checked CRM/Telemedicine, ABDM/FHIR/HL7/DICOM queue, gate-locked M22/M23/M38/M39 (`13/13` integration + `40/40` unit tests).
  - `HeapCare.Web` PR `#360` (`feat/w4-ecosystem-interoperability-gated`) — `Wave4EcosystemWorkspace.tsx`.
  - `HeapCare.OtpService` (Security Hold honored) & `HeapCare.Mobile` (M23 gate honored).
- **Final Gate Matrices**: Created `qa/40-module-acceptance-matrix.md`, `qa/40-module-dependency-matrix.md`, and `qa/40-module-release-readiness.md`.

### Standards-Based Governance & Local Full-Stack QA Checkpoint (2026-12-22)

- **Governance Formalization (`HeapCare.Doc` PR `#350`, merged `7dd6769`)**: Recorded standards-based defaults in `product/decisions/standards-based-governance-approval-2026-12-22.md` (WHO ICD-10 / NRCES SNOMED-CT under ADR-022, Option C `CareFacility`/`FacilitySite`, `#200` IPD permission unlock, `#180`/`#110` TenantAdmin, `#254` Billing Identity, `#245` Clinical Privileges, and M37 RPO ≤ 15 min / RTO ≤ 60 min).
- **ADR-022 Structured Diagnosis & `#200` IPD Unlock**:
  - `HeapCare.Api` PR `#245` merged (`d12a73d`) — `StructuredDiagnosis` entity, migration `20261222120805_AddStandardsStructuredDiagnosisAndIpdUnlock`, append-only correction (`AmendsDiagnosisId`), `StructuredDiagnosisAdr022ApiTests`, and `InpatientPermissions.*` set to `IsAssignable: true` while remaining excluded from default `SystemRoles` (`29/29` targeted integration tests + `40/40` unit tests passed).
  - `HeapCare.Web` PR `#361` merged (`ecaf8ce`) — ADR-022 ICD-10/SNOMED-CT signing UI in `PatientChartLongitudinalPanel.tsx` (`97/97` clinical Vitest tests passed).
- **Post-Merge Integrated & Local Full-Stack QA**:
  - `HeapCare.Local` CI run [#51057208423](https://github.com/HeapCare/HeapCare.Local/actions/runs/51057208423) (`api_ref=main`, `web_ref=main`, `observability_ref=main`) completed with `success`.
  - Local 9-service `heapcare-fullstack-ci` stack verified `verify-authenticated-tenancy.py` (passed), `npm run test:e2e:real-oidc` on Chromium (`36/36` passed), and `15/15` per-user UI persona captures (`0` page errors).

### Final Implementation & Verification Drive (2026-12-23)

- **`HeapCare.Api` PR `#246` (`8336276`) & `HeapCare.Web` PR `#363` (`8de7f4c`)**: Unified `HospitalAdmin` delegable permissions across `TenantRoleAdministrationService` and `TenantMembershipAdministrationService`, and restored `ClinicalUser` baseline in `real-keycloak-pkce.spec.ts`.
- **`HeapCare.Local` PR `#158` (`5eabfc0`)**: Verified ADR-022 `ICD-10` / `SNOMED-CT` structured diagnoses, append-only correction, `FacilityViewer` `403`, cross-hospital `404` isolation, and `#200` IPD governed delegation in `verify-authenticated-tenancy.py` (`0` CI failures).
- **M24 `HeapCare.OtpService` PR `#4` (`0e50bf6`)**: Implemented provider-neutral `HeapCare.OtpService.Core` (CSPRNG, keyed `HMACSHA256`, `FixedTimeEquals`, atomic consumption, rate-limiter, PII/code redaction, `OtpSecurityHoldOptions` active) with `5/5` security/concurrency tests passing.
- **M23 `HeapCare.Mobile` PR `#5` (`a0e5a47`)**: Implemented `@heapcare/mobile-portal-sdk` (`MobileSessionManager`, `HeapCareMobilePortalClient`, DPDP consent & `409 ActivationGated` handling) with `tsc` + `3/3` Vitest tests passing.
- **M40 & Feature Register Reconciliation**: Added `qa/m40-manual-hospital-acceptance-checklist.md` and reconciled `product/feature-register.md` and `qa/40-module-acceptance-matrix.md`.

---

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

1. Capture post-merge Web mainline replay evidence for M14 and M20 when available.
2. Add real-Keycloak/browser cross-hospital acceptance for the new M14/M20 workspaces before treating the slices as broader acceptance-ready.
3. Keep the master issue #268 aligned with each evidence checkpoint while preserving historical context.
4. Continue the next safe vertical slice only after the clinical, privacy, legal, commercial, and production approval gates remain explicit.


## 2026-12-23 Pre-Commercial Governance & Technical Readiness Checkpoint
- `HeapCare.Api #248`: Implemented `GovernanceApprovalRecord` + fail-closed validation + immutable audit trail, `TerminologyReleaseLicense` content-import gate, `HospitalIpdPolicy` defaults, 7-state clinician credential constants, `PrivacyNoticeTemplate` + `RetentionPolicyRule` + dry-run/legal-hold disposal gate, inactive-by-default `HospitalTaxProfile` + `DEMO — NOT A TAX INVOICE` watermark, and `IKeyManagementService` with two-person recovery custody (`PreCommercialGovernanceApiTests` `1/1` PostgreSQL 16 + `HeapCare.UnitTests` `42/42`).
- `HeapCare.Web #365`: Enforced `DEMO — NOT A TAX INVOICE` on operational invoices and payment receipts (`65/65` Vitest files, `618/618` tests, contrast checks, and `tsc -b && vite build` passed).
- `HeapCare.OtpService`: Verified `5/5` security tests (`SecurityHoldActive` preserved).
- `HeapCare.Database`: Executed `verify-encrypted-local.sh` synthetic encrypted backup & PITR rehearsal (`3.426s` total, passed).
- `HeapCare.Doc #353`: Added `qa/pre-commercial-security-kms-assessment-package-2026-12-23.md` and `qa/offsite-dr-and-synthetic-rehearsal-runbook-2026-12-23.md`.

## 2026-12-24 Indian Hospital Product Decisions, UI Audit & 40-Module Reconciliation Checkpoint
- **Merged Mainlines Verified:** `HeapCare.Api` (`a947944`, `#249`), `HeapCare.Web` (`89b9afc`, `#366` + `#367`), `HeapCare.Local` (`fff7b3f`, `#159`), `HeapCare.Doc` (`385717a`, `#354`), `HeapCare.Database` (`6cfde20`, `#10`), `HeapCare.Observability` (`195f307`, `#19`), `HeapCare.ApiClient` (`49e63c5`, `#7`), `HeapCare.Caching` (`870ed74`, `#8`), `HeapCare.OtpService` (`0e50bf6`, `#4`), `HeapCare.Mobile` (`a0e5a47`, `#5`), `HeapCare.Site` (`514e092`, `#21`).
- **Billing & Responsive UI (`#249`, `#366`, `#367`):** Removed `DEMO` invoice/receipt watermarks; eliminated sidebar overlap and mobile overflow; Wave F live Playwright audit across `1920x1080`, `1600x900`, `1366x768`, `1280x720`, `1024x768`, `768x1024`, `390x844`, `360x800`, `320x812` (400% zoom reflow), and `640x360` (200% zoom reflow) plus `en-IN`/`hi-IN`/`mr-IN` locale switching passed **100/100** checks (`0` failures).
- **Automated Test Suites Executed:** `HeapCare.UnitTests` (`42/42`), `HeapCare.ApiClient.Tests` (`32/32`), `HeapCare.Caching.Tests` (`15/15`), `HeapCare.Observability.Tests` (`21/21`), `HeapCare.OtpService.Tests` (`5/5`), `HeapCare.Mobile` (`3/3`), `HeapCare.Web` (`65/65` files, `618/618` tests, 12+5 contrast checks, `tsc -b && vite build`; pagination timeout flake fix in Web PR `#368`), and `validate_feature_register.py` (`109` atomic rows).
- **Decision & External Approval Registers Published:** `product/decisions/indian-hospital-product-defaults.md`, `product/decisions/indian-hospital-role-permission-matrix.md`, `product/decisions/indian-hospital-workflow-policy.md`, `product/decisions/indian-healthcare-regulatory-source-register.md`, and `qa/external-approval-evidence-register.md`.
- **Training Delivery:** All 28 bilingual `1920x1080` live-operation training videos (14 workflows × EN/HI) verified via `ffprobe` in `QA/DEMO/`, with synced `.srt` subtitles in `HeapCare.Doc #354`.
