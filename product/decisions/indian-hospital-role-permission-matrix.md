# Indian Hospital Role-to-Module-to-Permission Matrix

**Status:** `Product Owner Delegated Decision — Approved for Product Implementation`  
**Effective Date:** 2026-12-24  
**Scope:** Baseline system roles and governable custom/scoped roles in HeapCare (`#180`, `#200`, `#245`, `#254`). This documents technical RBAC/ABAC boundaries; hospital-specific privilege grants require Medical Administration / Hospital Admin approval.

---

## 1. Core Authorization Rules

1. **Deny-by-default & Same-Assignment Scope:** Every API endpoint enforces `[Authorize]` / explicit policy checks; permissions from Assignment A cannot be combined with Hospital/Department scope from Assignment B.
2. **Separation of Clinical & IT Authority:** `TenantAdmin` and `HospitalAdmin` cannot self-grant clinical signing, prescribing, or `ClinicalPrivilege` approval (`#180`, `#245`).
3. **Maker-Checker & Non-Self-Approval:** Privileged access reviews, PO approvals, refunds/credit notes, MPI merges, and clinical privilege approvals prohibit self-approval (`403 Forbidden`).
4. **Activation & Security Holds:** `M22`, `M23`, `M38`, `M39` return `409 Conflict` unless `TenantEntitlement.ActivationGateStatus == "Approved"`; `M24` (`HeapCare.OtpService`) enforces `SecurityHoldActive`.

---

## 2. Role-to-Module-to-Permission Matrix

| Role | Visible Modules | Permitted Actions (Read/Write/Approve) | Scope | Patient Identity & Clinical Access | Export / Audit | Prohibited / Maker-Checker |
|---|---|---|---|---|---|---|
| **Platform Operator** | M01, M35, M36, M37 | Provision/suspend tenants, plans, entitlements, observability health | Platform | **No** patient identity or clinical chart access | Audit metadata only | Cannot read PHI/billing or approve hospital clinical privileges |
| **Tenant Administrator** | M01, M02, M31–M34 | Manage hospitals/depts, invite/deactivate users, delegate non-clinical roles | Tenant | **No** automatic patient/clinical/billing ledger access | Tenant config & audit logs | Cannot assign `ClinicalUser` without `#245` medical approval; cannot delete hospitals by default |
| **Hospital Administrator** | M01–M04, M17, M20–M21, M26–M32 | Hospital config, beds/wards, staff profiles, custom roles (bounded by own perms), governed `#200` IPD delegation | Single Hospital | Minimal admin view; no clinical signing/prescribing | Hospital audit & compliance reports | Cannot self-approve access reviews or approve clinical credentials |
| **Facility Manager** | M04, M21 | Manage wards/rooms/beds (`Available`/`Cleaning`/`Blocked`), assets, PM work orders | Hospital / Facility | **No** clinical notes or billing ledger | Facility/asset logs | Cannot override `Blocked` bed without `BedBlockedOverride` |
| **Facility Viewer** | M01, M21 (read-only) | View facility structure and asset status | Hospital / Facility | **No** patient identity, clinical, or billing (`403` verified) | None | All mutations denied (`403 Forbidden`) |
| **Patient Registrar / Receptionist** | M03, M04, M05 (queue), M17 (if scoped) | Search/register patients, review duplicate warnings, book/check-in appointments, manage OPD walk-in queue | Hospital / Dept | Patient demographics & MRN; **no** clinical chart notes | Registration & queue slips | Cannot auto-merge MPI duplicates or access clinical diagnosis/Rx |
| **Doctor / Clinical User** | M05, M06–M08, M10–M13, M15–M16, M25, M38 (gated) | Encounter docs, vitals, structured ICD-10/SNOMED-CT diagnoses, e-Rx, lab/rad/IPD admission requests; signing requires verified `#245` privilege | Hospital / Dept | Identity-confirmed patient chart & visit history | Signed clinical summaries | Cannot alter signed records (append-only amendments only); cannot dispense or self-approve credentials |
| **Admission Coordinator** | M06 | Request/admit IPD episodes, reserve/assign/transfer beds, operational discharge (requires `#200` assignable perms) | Hospital / Ward | Admission demographics & bed board | Bed census | Cannot clinical-sign discharge summary or override blocked bed without permission |
| **Nurse** | M08 (read), M09, M11 | Ward census, care plans, vitals flowsheets, SBAR handover, MAR administration (separate from Rx/dispensing) | Hospital / Ward | Identity-confirmed ward patient MAR & chart | Nursing handover logs | Cannot prescribe, dispense pharmacy stock, or alter doctor signatures |
| **Pharmacist** | M14, M20 (requisitions) | Review pending Rx hand-offs, acknowledge/reject (reasoned), FEFO batch dispense, substitutions, returns, recalls | Hospital | Rx-scoped patient identity | Dispensing & recall logs | Separate from MAR administration; cannot sign clinical orders |
| **Lab / Radiology / Blood Bank Tech** | M12, M13, M15 | Order worklist, specimen/study capture, crossmatch gate (`409` if uncrossmatched), immutable result verification | Hospital / Dept | Order-scoped identity | Verified diagnostic reports | Cannot edit verified reports |
| **Billing Executive / Cashier** | M17, M18, M19 (handoff) | Service charges, invoices, payment allocation, deposits, receipts, daily collection; refunds require approval | Hospital | `#254` minimal identity (`Name` + `MRN` only with `billing.patient.identity.read`; DOB hidden) | Invoices, receipts, daily collection | Cannot read clinical notes; cannot self-approve refunds/credit notes |
| **Procurement Officer / Storekeeper** | M20 | Requisitions, vendor quotes, POs (maker-checker), GRN inspection, batch/expiry stock ledger, transfers | Hospital | **No** patient/clinical access | Stock & PO ledger | Maker-checker PO approval; negative stock blocked |
| **Quality / Safety / Legal / Auditor** | M26–M29, M31–M32 | NABH indicators, incident/HAI/CSSD logs, MLC/legal hold, DSRs, immutable audit logs | Tenant / Hospital | Scoped to legal/quality workflow | Audit & compliance exports | Non-self-review enforced (`403`); read-only on clinical care |
| **Patient / Guardian (M23)** | M23 (gated) | Portal link, consent, own records/appointments (only when `M23` activation gate is `Approved`) | Self / Verified Guardian | Own/dependant records only | Own downloads | Blocked (`409 Conflict`) while M23 activation-gated |

---

## 3. Acceptance Evidence

- `HeapCare.Api`: `TenantPermissionCatalogTests`, `PreCommercialGovernanceApiTests`, `GovernanceAndFacilityOpsW2ApiTests`, `IpdChartNursingM06M08M09ApiTests`, `PharmacyApiTests`, `BillingRevenueCycleM17ApiTests`.
- `HeapCare.Local` (`fff7b3f`): Real-Keycloak OIDC/PKCE multi-role & cross-hospital isolation acceptance (`#158`, `#159`).
