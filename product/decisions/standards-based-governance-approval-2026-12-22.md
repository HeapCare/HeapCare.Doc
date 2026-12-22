# Standards-Based Governance & Architecture Decisions (2026-12-22)

Status: **Adopted (Standards-Based Baseline)**

This record formalizes the product, clinical, privacy, and operational governance decisions required by ADRs and issue worksheets using established healthcare & security standards (WHO ICD-10, NRCES SNOMED CT, ABDM/DISHA/DPDP Act 2023, NABH, NIST/OWASP least privilege):

1. **TenantAdmin & Delegation Model (`#180` / `#110`)**:
   - Approved: Hospital/department creation & updates, audited user invitation/deactivation, delegation of `HospitalAdmin`, `FacilityManager`, `FacilityViewer`, and `PatientRegistrar`.
   - Restricted: `ClinicalUser` delegation remains denied to IT `TenantAdmin` until Medical Administration verifies `ProfessionalCredentialEvidence` and approves `ClinicalPrivilege` (`#245`).
   - Least privilege: Custom roles bounded by creator's own permissions; no automatic read access to patient records or billing ledgers; hospital deletion denied by default.
2. **Multi-Hospital & Clinic Organization Structure (`ADR-019`)**:
   - Adopted **Option C** (`CareFacility` + `FacilitySite`), preserving existing Hospital IDs and preventing automatic cross-hospital patient-data sharing.
3. **Patient Identity & Billing Access (`#254`)**:
   - Minimum-necessary identity (`PatientName` + `MRN` on invoice details; `DOB` hidden unless explicitly required); hospital-scoped ledger; same-assignment enforcement of `billing.patient.identity.read`.
4. **Structured Diagnosis & Clinical Terminology (`ADR-022`)**:
   - Adopted **ICD-10 (WHO / ABDM)** and **SNOMED CT (NRCES India)** as the governed terminology systems.
   - Semantics: `Primary` / `Secondary` diagnosis role; `Provisional` / `Confirmed` / `RuledOut` / `EnteredInError` clinical status.
   - Immutability & corrections: Signed diagnoses (`SignedBySubject`, `SignedAtUtc`) are immutable; corrections are append-only (`AmendsDiagnosisId` + mandatory `CorrectionReason`), marking the superseded entry `EnteredInError`.
5. **IPD Admission & Bed Management (`#200`)**:
   - Separate audited workflows: `Admit` -> `BedPlacement` -> `BedTransfer` -> `ClinicalDischarge` -> `FinancialSettlement`.
   - Admission allowed prior to bed allocation; 6-state bed model (`Available`, `Reserved`, `Occupied`, `Cleaning`, `Blocked`, `OutOfService`); blocked-bed override restricted to `InpatientPermissions.BedBlockedOverride`; no automatic cross-hospital transfers.
   - Dedicated `InpatientPermissions` (`inpatient.read`, `inpatient.admission.admit`, `inpatient.bed.assign`, `inpatient.bed.transfer`, `inpatient.admission.cancel`, `inpatient.discharge`) unlocked (`IsAssignable: true`) for governed hospital-scoped role assignments.
6. **Doctor Identity & Clinical Privileges (`#245`)**:
   - Individual doctor OIDC identity linked to `StaffProfile`, verified `ProfessionalCredentialEvidence`, and effective-dated `ClinicalPrivilege` approved by Medical Administration.
7. **Backup & Disaster Recovery Targets (`M37`)**:
   - Tier-1 hospital objectives: `RPO <= 15 minutes`, `RTO <= 60 minutes`, AES-256-CBC + HMAC-SHA256 encrypted backups verified prior to restore (`HeapCare.Database`).
8. **Restricted & Safety-Gated Capabilities (`M22`, `M23`, `M38`, `M39`, `OtpService`)**:
   - `AiAssistSuggestion` (M38) and `IotDeviceReading` (M39) require explicit human clinician review and never auto-diagnose or auto-prescribe.
   - `M22`, `M23`, `M38`, `M39` remain server-enforced disabled (`409 Conflict`) unless `TenantEntitlement.ActivationGateStatus == "Approved"`.
   - `HeapCare.OtpService` remains on security hold until external SMTP credential rotation is confirmed.
