# HeapCare Definitive Role Inventory & Permission Matrix

Derived directly from `HeapCare.Api` (`TenantRoles`, `TenantPermissionCatalog`, `AuthorizationPolicies`) and `HeapCare.Web` route guards.

| # | Role / Persona | System / Governed Type | Scope | Key Permitted Modules | Explicit Restrictions | Training Video ID |
|---|---|---|---|---|---|---|
| 1 | Platform Operator | `PlatformOperator` (Global) | Platform | M01, M35, M36 | Denied patient records, clinical charts, billing ledgers | `01-platform-operator` |
| 2 | Tenant Administrator | `TenantAdmin` (System) | Organization | M01 (`FacilitySite`), M02, M33 | Denied `patient.*`, `clinical.*`, `billing.*`, `facility.delete`, `ClinicalUser` | `02-tenant-admin` |
| 3 | Hospital Administrator | `HospitalAdmin` (System) | Hospital | M02 (Custom Roles), M20, M21, M26–M29, M31, M32, M34 | Cannot self-approve clinician credentials, access reviews, or POs | `03-hospital-admin` |
| 4 | Facility Manager | `FacilityManager` (System) | Hospital | M01 (Departments, Wards, Rooms, Beds) | `403` on patient search, clinical notes, billing, audit | `04-facility-manager` |
| 5 | Facility Viewer | `FacilityViewer` (System) | Hospital | M01 (Read-only structure & checklist) | Read-only; all writes, clinical, and billing routes return `403` | `05-facility-viewer` |
| 6 | Patient Registrar & Cashier | `PatientRegistrar` + Billing | Hospital / Dept | M03, M04, M17 | Minimized billing identity (Name + MRN); no clinical note writes | `06-patient-registrar-cashier` |
| 7 | Doctor / Clinical User | `ClinicalUser` (Verified/Unverified) | Hospital / Dept | M05, M08, M06 (Request), M25 | Unverified = draft only (`403` sign); no pharmacy dispense or IPD self-approve | `07-doctor-clinical-user` |
| 8 | IPD Coordinator | Governed Custom Role (`inpatient.admit`) | Hospital | M06 | Cannot self-approve own clinical requests; cross-hospital transfer blocked by default | `08-ipd-coordinator` |
| 9 | Nursing & MAR Staff | Governed Custom Role (`nursing.*`) | Hospital / Ward | M09 | `IdentityConfirmed` required on MAR; cannot edit e-Rx or dispense pharmacy stock | `09-nursing-mar` |
| 10 | Pharmacist | Governed Custom Role (`pharmacy.*`) | Hospital | M14 | Cannot edit signed e-Rx or record Nursing MAR | `10-pharmacist` |
| 11 | Diagnostics & Acute Teams | Governed Custom Roles (`diagnostics.*`, `bloodbank.*`, `ed.*`, `ot.*`, `icu.*`, `specialty.*`) | Hospital / Dept | M07, M10–M13, M15, M16 | Blood Issue blocked without Crossmatch (`409`); OT Start blocked without WHO Checklist (`409`) | `11-diagnostics-acute-care` |
| 12 | Procurement, Assets & Finance | Governed Custom Roles (`asset.*`, `procurement.*`, `insurance.*`, `accounting.*`) | Hospital | M18, M19, M20, M21 | Negative stock blocked; unbalanced GL blocked; maker-checker PO/refunds | `12-procurement-assets-finance` |
