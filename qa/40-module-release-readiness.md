# HeapCare 40-Module Release Readiness Assessment


> **Pre-commercial Product Owner baseline (2026-12-23):** HeapCare is currently a standalone software product with no registered legal entity, GSTIN, or hospital partner. Product-level engineering defaults are recorded separately from external approvals. See the [Pre-Commercial Governance Baseline](../product/governance/pre-commercial-governance-baseline-2026-12-23.md) and [Pre-Commercial Approval & Evidence Register](pre-commercial-approval-evidence-register-2026-12-23.md). Do not interpret Product Owner decisions as hospital, legal, clinical, licensing, tax, independent security, or accessibility approval.

**Assessment Date:** 2026-12-22
**Overall Programme Status:** Technical implementation across **M01–M40** and all **11 repositories** is complete with PostgreSQL integration tests, Vitest suites, EF Core migrations, CodeQL, and Docker/Keycloak CI acceptance (`HeapCare.Local` runs `#51000715988`, `#51050466747`, and `#51057208423`). Standards-based governance decisions (`HeapCare.Doc #350`), ADR-022 ICD-10/SNOMED-CT structured diagnoses (`HeapCare.Api #245`, `HeapCare.Web #361`), and `#200` governed IPD permission unlock (`IsAssignable: true`, excluded from default `SystemRoles`) are merged to `main`. **Production deployment remains gated** on the external hospital, clinical, privacy, financial, DR, and security sign-offs below.

## Mandatory Pre-Production Gates

1. **Clinical & Governance Approvals:**
   - Hospital-level WHO ICD-10 / NRCES SNOMED-CT licence & medical-board sign-off (ADR-022 technical delivery merged in `API #245` / `Web #361`).
   - Hospital IPD operational SOP & governed role-assignment sign-off (`#200` `IsAssignable: true` unlock merged in `API #245`; excluded from default `SystemRoles`).
   - Issue `#245` medical-administration credential & privilege ownership.
2. **Privacy, Legal & Security Gates:**
   - DPDP Act consent wording, legal-hold retention schedules, and DPO sign-off (M28/M32).
   - `HeapCare.OtpService` security hold & SMTP credential revocation confirmation (M24).
   - Independent penetration test & production key/KMS custody (M31/M37).
3. **Restricted Capability Activation Gates (Disabled by Default):**
   - `M22` (HR & Payroll), `M23` (Patient Portal & `HeapCare.Mobile`), `M38` (AI Ops), `M39` (Smart Hospital IoT) remain server-enforced disabled (`409 Conflict`) unless `TenantEntitlement.ActivationGateStatus == "Approved"`.
4. **Finance, DR & Usability Gates:**
   - GST/statutory invoicing approval (M17/M19), live offsite PITR DR drill (M37), and manual hospital accessibility/usability evaluation (M40).


## 2026-12-23 Pre-Commercial Technical Readiness Update
- **Technical Controls Delivered (`HeapCare.Api #248`, `HeapCare.Web #365`):** Fail-closed governance approvals & audit trail, terminology licensing gate, IPD configurable policy, 7-state clinician credential constants, retention dry-run & legal-hold enforcement, `DEMO — NOT A TAX INVOICE` invoice/receipt watermarking, provider-neutral KMS abstraction (`IKeyManagementService`), `HeapCare.Database` local synthetic encrypted backup/PITR rehearsal (`3.426s`), security/KMS package (`qa/pre-commercial-security-kms-assessment-package-2026-12-23.md`), and offsite DR runbook (`qa/offsite-dr-and-synthetic-rehearsal-runbook-2026-12-23.md`).
- **External Approvals Still Pending:** All external clinical, legal, licensing, GST, KMS, penetration-test, offsite DR, and hospital-usability gates above remain required before production operation.
