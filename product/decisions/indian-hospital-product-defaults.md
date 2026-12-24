# Indian Hospital Product Defaults

**Status:** `Product Owner Delegated Decision — Approved for Product Implementation`  
**Effective Date:** 2026-12-24  
**Scope:** Platform-wide defaults across HeapCare M01–M40 (technical implementation defaults; **does not** constitute hospital, regulator, medical board, CA, legal, DPO, or independent security approval).

---

## 1. Decision Summary

| Area | Adopted Default | Classification | Configurable Boundary | External Approval Required |
|---|---|---|---|---|
| **Organisation Hierarchy** | `Tenant -> Organisation -> Hospital -> Facility/Site -> Department -> Unit/Ward -> Room -> Bed` (`ADR-019` Option C) | Product choice / Safety boundary | Tenant & Hospital structural hierarchy | Hospital legal-entity / registration mapping |
| **Tenancy & Scope Isolation** | Strict server-side `TenantId` + `HospitalId` + `DepartmentId` isolation; no combining permission from Role A with scope from Role B | Statutory / Privacy-by-design (`DPDP Act 2023`) | Scoped role assignments per user | Hospital IAM / DPO sign-off |
| **Locale, Currency & Time Zone** | `en-IN` default (`hi-IN`, `mr-IN` supported); Currency `INR`; Time zone `Asia/Kolkata` | Product choice / Regional default | Per-facility locale/timezone & FY numbering | Hospital operational sign-off |
| **Financial Year & Numbering** | April–March Indian FY (`YYYY-YY`); hospital-scoped invoice & receipt sequences | Recommended Indian accounting practice | Configurable sequence prefixes per hospital | CA / Finance sign-off |
| **Patient Identity (MPI)** | Hospital-scoped unique MRN; duplicate warning + two-person human-reviewed merge; no automatic merge; no unrestricted cross-hospital discovery | Accreditation expectation (`NABH 6th Ed.`) / Privacy | Duplicate-matching thresholds & merge reviewers | Hospital Medical Records & Privacy SOP |
| **Clinical Documentation** | Encounter-linked, identity-confirmed, signed immutability (`AmendsDiagnosisId` / append-only amendments); `ClinicalUser` has no auto-signing/prescribing without verified credentials & privileges (`#245`) | Medical ethics / `NABH 6th Ed.` | Hospital terminology licences (WHO ICD-10 / NRCES SNOMED CT) | Medical Administration & Terminology Licence |
| **Billing & Tax Classification** | Professional `Invoice` and `Payment Receipt` headings (Web `#366`, Api `#249`); no `DEMO` customer-facing watermark; statutory tax invoice gated on validated tenant `HospitalTaxProfile` | Statutory (`GST` / Accounting) | Per-hospital `HospitalTaxProfile` (GSTIN, HSN/SAC, place of supply) | Registered Legal Entity + GSTIN + CA sign-off |
| **Disaster Recovery Targets** | Engineering targets: `RPO <= 15 minutes`, `RTO <= 60 minutes`; AES-256-CBC + HMAC-SHA256 encrypted backups (`HeapCare.Database #10`) | Recommended practice | Retention & offsite replication target | Infrastructure KMS custody & live offsite DR drill |

---

## 2. Alternatives Considered & Rationale

1. **Flat single-hospital tenant vs. Multi-level `CareFacility` + `FacilitySite`:** Rejected flat single-hospital model because Indian hospital groups operate both multi-branch hospitals and independent clinics; Option C preserves existing `HospitalId` boundaries without leaking MPI data across hospitals.
2. **Disabling billing until GSTIN is configured vs. Non-statutory `Invoice`:** Rejected blocking billing; hospitals without GST registration (or exempt healthcare services) require immediate operational `Invoice` and `Payment Receipt` documents without fabricating GSTINs or claiming statutory tax-invoice status (`HeapCare.Api #249`, `HeapCare.Web #366`).
3. **Auto-merging suspected duplicate patients vs. Two-person human review:** Rejected auto-merge due to irreversible clinical safety risk; source MRNs and audit trails are preserved.

---

## 3. Implementation & Test Evidence

- `HeapCare.Api` (`a947944`): `PreCommercialGovernanceService`, `HospitalTaxProfile`, `TerminologyReleaseLicense`, `HospitalIpdPolicy`, `IKeyManagementService`, `BillingContracts` (`HeapCare.UnitTests` 42/42).
- `HeapCare.Web` (`89b9afc`): `en-IN` / `hi-IN` / `mr-IN` localization, professional `Invoice` / `Payment Receipt` rendering (`#366`), responsive 9-viewport layout (`#367`), 65/65 Vitest files (618/618 tests).
- `HeapCare.Database` (`6cfde20`): `backup-encrypted.sh`, `pitr-rehearsal.sh`, `verify-postgres-backup.sh` (`#10`).
