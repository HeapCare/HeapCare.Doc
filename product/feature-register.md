# HeapCare Master Feature Register

**Baseline:** 2026-12-01  
**Authority:** [Enterprise Master Product Roadmap](enterprise-master-roadmap.md)  
**Master tracker:** [HeapCare.Doc #268](https://github.com/HeapCare/HeapCare.Doc/issues/268)

This is the first module-level register covering all 40 master catalogue modules. It is not yet the atomic feature register: each module must be decomposed into testable feature rows with unique IDs, workflow, actor, permission, data scope, API/DB/UI design, audit, validation, dependencies, acceptance criteria, tests and evidence. Do not infer completion of every capability in a module from its module-level status.

## Status rules

- **Partial:** at least one useful foundation exists, but required master behaviours are not complete and integrated.
- **Planned:** no production-usable module implementation is evidenced in the current baseline.
- **Deferred / optional:** retained in master scope but excluded from the first independent-hospital core release.
- **Under validation:** an owner or domain stakeholder must approve the policy/workflow before implementation.

"Implemented — verified" is intentionally not used at module level in this initial register because none of the broad module groups has been proven complete across the full catalogue definition.

## Master module register

| Module ID | Module | Primary phase | First-hospital core? | Initial status | Evidence / remaining focus |
|---|---|---:|---|---|---|
| HC-M01 | Platform Administration & Multi-Tenant Management | 1 | Foundation | Partial | Tenant/hospital foundations exist; facility hierarchy, onboarding/offboarding, entitlements, usage and approval-gated platform support remain |
| HC-M02 | User, Identity & Access Management | 1 | Yes | Partial | OIDC, memberships and scoped-role foundations exist; identity lifecycle, clinical privilege enforcement, access review, MFA/PAM and governance remain |
| HC-M03 | Patient Registration & MPI | 1 | Yes | Partial | Registration and hospital MRN foundations exist; duplicate lifecycle, reviewed merge, consent, guardians, verification and approved cross-hospital access remain |
| HC-M04 | Appointment & Scheduling Management | 1 | Yes | Partial | Provider availability, appointments and queue foundation exist; complete scheduling, waitlist, reminder, no-show and concurrency acceptance remain |
| HC-M05 | OPD Management | 1 | Yes | Partial | Check-in, queue and encounter foundation exist; verified doctor consultation, diagnosis, signed prescription/orders and end-to-end OPD remain |
| HC-M06 | IPD Management | 2 | Yes | Partial | Admission/list/detail/initial bed assignment/transfer API foundation exists; approval, bed lifecycle, nursing/doctor UI, discharge and permissions remain |
| HC-M07 | Emergency & Trauma Management | 2 | Hospital-dependent | Planned | Emergency registration, triage, trauma, MLC, urgent orders and transfer workflow |
| HC-M08 | EMR/EHR | 1–2 | Yes | Partial | Patient Chart summary/prior OPD history exists; longitudinal record, problem/allergy/medication lists, terminology, documents and governed signatures remain |
| HC-M09 | Nursing Management | 2 | Yes for IPD pilot | Planned | Assessments, care plans, observations, handover, tasks, MAR and escalation |
| HC-M10 | Operation Theatre Management | 2 | Hospital-dependent | Planned | OT scheduling, pre-op/consent, safety checklist, anaesthesia, operation notes and recovery |
| HC-M11 | ICU/CCU/HDU Management | 2 | Hospital-dependent | Planned | Critical-care bed, observations, infusion/ventilator documentation and escalation |
| HC-M12 | Laboratory Information System | 3 | Basic diagnostics | Planned | Catalogue, order, sample, worklist, result validation, critical value and report |
| HC-M13 | Radiology Information System & PACS | 3 | Basic diagnostics | Planned | Imaging order/schedule, modality worklist, reporting, DICOM/PACS and image access |
| HC-M14 | Pharmacy Management | 3 | Yes | Planned | Signed-prescription hand-off, pharmacist validation, dispense/returns, formulary and batch/expiry stock |
| HC-M15 | Blood Bank & Transfusion Management | 2–4 | Hospital-dependent | Planned | Donor/component, cross-match, reservation, issue/return, transfusion and reaction traceability |
| HC-M16 | Specialty & Allied Healthcare Management | 4 | Optional by service | Planned | Configurable specialty workflows such as dialysis, physiotherapy, endoscopy, oncology and MCH |
| HC-M17 | Billing & Revenue Cycle Management | 3 | Yes | Partial | Initial OPD catalogue, invoice, payment, receipt and collection; patient ledger, IPD/other charges, refunds, GST/statutory and reconciliation remain |
| HC-M18 | Insurance, TPA & Government Schemes | 4 | Optional by customer | Planned | Eligibility, preauthorization, claims, queries, settlement and scheme-specific workflows |
| HC-M19 | Accounting & Financial Management | 4 | Optional integration/module | Planned | General ledger, AP/AR, vouchers, reconciliation, cost centres, budgets and ERP integration |
| HC-M20 | Procurement & Inventory Management | 3 | Basic stores/pharmacy | Planned | Requisition, PO, receiving, stock transfer/adjustment, vendor, batch/serial and valuation |
| HC-M21 | Hospital Facilities & Asset Management | 4 | Optional | Planned | Asset registry, maintenance, calibration, utilities, housekeeping and facility inspections |
| HC-M22 | Human Resources & Payroll | 4 | No; optional | Deferred / optional | Employee master, recruitment, workforce scheduling, attendance, leave, payroll and competency |
| HC-M23 | Patient Portal & Mobile Application | 5 | No; later | Deferred / optional | Patient identity, self-service, records, appointment, payment, consent and mobile |
| HC-M24 | Patient Communication & Relationship Management | 5 | Basic reminders later | Planned | SMS/email/WhatsApp, consent/preferences, templates, delivery state, feedback and grievance |
| HC-M25 | Telemedicine & Virtual Care | 5 | No; later | Planned | Virtual booking, consent, secure consultation, documentation, payment and follow-up |
| HC-M26 | Quality Management & NABH Readiness | 4 | Governance increment | Planned | Policy/SOP, audit, findings, CAPA, evidence, quality indicators and readiness dashboards |
| HC-M27 | Patient Safety & Infection Prevention | 2–4 | Safety essentials | Planned | Incident/near-miss, infection surveillance, isolation, sterilization/CSSD, waste and CAPA |
| HC-M28 | Legal, Consent & Medical Records Management | 2–4 | Yes, essential consent | Planned | Treatment/procedure/guardian consent, MLC, birth/death, DAMA/LAMA, retention/release/correction |
| HC-M29 | Analytics, Dashboards & Reporting | 1/4/6 | Basic operations | Partial | Initial overview/collection visibility exists; trusted KPI definitions, role scope, advanced analytics and exports remain |
| HC-M30 | Healthcare Integration & Interoperability | 5 | Limited integrations | Planned | ABDM/FHIR/HL7/DICOM, partner registry, webhooks, retry/dead-letter, idempotency and conformance |
| HC-M31 | Security & Access Management | 1/7 | Yes | Partial | OIDC, tenant isolation, RBAC/scope foundations exist; PAM, break-glass, MFA, session/key controls, penetration tests and security operations remain |
| HC-M32 | Privacy & Data Governance | 1/7 | Yes | Partial | Tenant/data-scope and audit foundations exist; consent lifecycle, purpose-bound access, retention, portability, breach and DPDP assessment remain |
| HC-M33 | Workflow & Automation Engine | 4–6 | Core workflow states first | Planned | Configurable approvals, tasks, escalation, SLA, versioning and workflow analytics |
| HC-M34 | Document & Template Management | 4–5 | Basic clinical/billing docs | Planned | Document repository, templates, branding, versioning, approval and access history |
| HC-M35 | Subscription & Commercial Management | 4 | HeapCare SaaS only | Planned | Plans, entitlements, usage, renewal, customer billing, suspension and tenant offboarding |
| HC-M36 | System Administration & Observability | 1/7 | Yes | Partial | Shared telemetry, metrics/logging and health foundations exist; reliable full tracing, alerting, incident and tenant usage remain |
| HC-M37 | Backup, Disaster Recovery & Business Continuity | 7 | Yes before production | Planned | Encrypted backup, restore tests, RTO/RPO, offsite strategy and DR drills |
| HC-M38 | AI-Assisted Healthcare Operations | 6 | No; later | Planned | Human-reviewed summaries, documentation, coding suggestions and operational predictions |
| HC-M39 | Smart Hospital & IoT Integration | 6 | No; later | Planned | Device registry, vitals, smart beds, pumps, ventilators, nurse call, cold-chain and monitoring |
| HC-M40 | Multilingual, Accessibility & User Experience | 1–7 | Yes | Partial | Web workspaces and accessibility foundation exist; complete role UX, localization, manual WCAG 2.2 AA and mobile/tablet review remain |

## Feature ID convention

Use a stable ID in this format:

- Module parent: **HC-M01**
- Feature: **HC-M01-001**
- Acceptance scenario: **HC-M01-001-AC01**
- Test/evidence reference: retain the feature ID in test names, PR descriptions or linked evidence where practical.

The module prefix maps to the catalogue number (M01 through M40). Feature numbers are assigned sequentially within each module and must never be reused.

## Feature-level record required before implementation

Each feature row / GitHub issue must include:

1. Feature ID and catalogue module.
2. User problem and measurable outcome.
3. Actors and user roles.
4. Preconditions, primary workflow, alternate flows and exception states.
5. Tenant/hospital/facility/department/patient/encounter data scope.
6. Permissions, segregation-of-duties and audit requirements.
7. Functional rules, validation, state transitions and concurrency/idempotency.
8. UI, API, database and integration requirements.
9. Privacy, security, clinical/statutory/accounting review status where relevant.
10. Acceptance criteria, automated tests, E2E evidence and manual validation.
11. Status, owner, dependencies, linked ADRs, PRs and target phase.

## Reconciliation policy

During Phase 0, existing issues and PRs must be mapped to one or more module/feature IDs. If an existing issue already owns the work, link it; do not create a duplicate merely to add an ID. Split oversized epics into testable features. Any feature not yet decomposed remains module-level only and cannot be marked fully implemented.

## First work items to atomize

- Doctor identity and effective clinical privilege enforcement.
- OPD consultation, diagnosis, prescription and pharmacy hand-off.
- OPD-to-IPD admission request, approval and episode continuity.
- IPD bed state/transfer/discharge and nursing/MAR.
- Patient-wise billing ledger and patient identity access decision.
- Tenant/facility-site organization hierarchy and access boundaries.
- Cross-browser/screen-reader accessibility acceptance.
- Backup/restore and production-readiness evidence.
