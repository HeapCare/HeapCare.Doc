# Indian Hospital Operational Workflow Policy

**Status:** `Product Owner Delegated Decision — Approved for Product Implementation`  
**Effective Date:** 2026-12-24  
**Scope:** End-to-end clinical, operational, and financial workflow state machines implemented in HeapCare (`M03–M21`, `M24–M28`). Hospital-specific SOP sign-offs remain tracked in `qa/external-approval-evidence-register.md`.

---

## 1. Patient Registration & MPI (M03)

- **Flow:** Search existing hospital patients -> Duplicate check (name/DOB/phone) -> Manual identity review acknowledgement -> Register patient + hospital-scoped MRN.
- **Duplicate Merge:** Strictly two-person reviewed (`RequestMerge` -> `ApproveMerge`/`RejectMerge`); source MRNs remain traceable and historical clinical/billing links are preserved.

## 2. Appointment, Queue & OPD Consultation (M04, M05, M08)

- **Flow:** Appointment booking or walk-in -> Check-in to department arrival queue (token-based; queue rows omit patient identity) -> Clinician opens queue-linked encounter -> Explicit patient identity confirmation (`I have verified the patient identity`) -> Clinical documentation (chief complaint, history, vitals, structured ICD-10 / SNOMED-CT diagnosis, e-prescription, lab/rad/IPD orders) -> Sign & close encounter.
- **Immutability:** Signed encounters, diagnoses (`ADR-022`), and prescriptions are immutable; amendments are append-only (`AmendsDiagnosisId` / reasoned Rx cancellation + replacement).

## 3. IPD Admission & Bed Lifecycle (M06, M09)

- **Separated Stages (`#200`):** `Admission Request` -> `Admission Approval` -> `Inpatient Episode Creation` -> `Bed Reservation` -> `Bed Assignment` -> `Bed Transfer` -> `Cancellation / Clinical Discharge` -> `Financial Settlement`.
- **6-State Bed Model:** `Available`, `Reserved`, `Occupied`, `Cleaning`, `Blocked`, `OutOfService`.
- **Safety Invariants:** Approving an admission does not auto-assign a bed; only `Available` (or matching `Reserved`) beds accept placement; overriding a `Blocked` bed requires `InpatientPermissions.BedBlockedOverride` and an audited reason.

## 4. Pharmacy & Medication Administration Separation (M09, M14, M20)

- **Four Audited Stages:**
  1. **Prescribing (Doctor, M05/M08):** Immutable signed prescription emits pharmacy hand-off.
  2. **Acknowledgement (Pharmacist, M14):** Acknowledge or reasoned reject (does not deduct stock).
  3. **Dispensing (Pharmacist, M14):** Full or partial dispensing using FEFO batch/lot allocation, tracking substitutions, returns, reversals, wastage, and batch recalls.
  4. **Administration (Nurse, M09):** MAR administration linked to valid order and patient identity confirmation.

## 5. Diagnostics, OT, ICU & Blood Bank Safety Gates (M07, M10–M13, M15)

- **Emergency (M07):** Acuity triage (`ESI/CTAS`-style levels), bay allocation, and disposition (`Discharge`, `Admit IPD`, `Transfer`).
- **OT (M10):** WHO Surgical Safety Checklist completion enforced before intra-op progression (`409 Conflict` if incomplete).
- **LIS / RIS (M12, M13):** Verified diagnostic reports are immutable; corrections create append-only addenda.
- **Blood Bank (M15):** Compatible crossmatch gate enforced (`409 Conflict` if uncrossmatched) prior to unit issue; transfusion reaction logging mandatory.

## 6. Billing, Procurement & Financial Controls (M17–M20)

- **Billing (M17):** Department + business-date queue selection (token-scoped) -> Service charges from effective-dated tariff -> `Invoice` issuance -> Payment allocation / deposits -> `Payment Receipt` -> Reasoned refunds/credit notes (maker-checker).
- **Procurement (M20):** Requisition -> Vendor quotation comparison -> Maker-checker PO approval -> GRN physical inspection (accepted/rejected, batch/expiry) -> Stock ledger with negative-stock prevention and optimistic concurrency.
