# HeapCare Enterprise Master Product Roadmap

**Document status:** Product-owner accepted master scope; estimates are planning ranges, not commitments  
**Version:** 1.0 | **Baseline:** 2026-12-02

**Canonical scope:** the complete 40-module HIMS/HIS feature catalogue supplied by the product owner.  
**Master program tracker:** [HeapCare.Doc #268](https://github.com/HeapCare/HeapCare.Doc/issues/268).  
**Companion:** [Enterprise UI reference wireframes](design/enterprise-ui-reference-wireframes.md)

> This is the authoritative long-term product scope and implementation sequence for HeapCare. Existing roadmaps, issue trackers and repository plans must be reconciled to it. A feature is not complete merely because a screen, API, schema or specification exists.

## 1. Product objective

HeapCare will become a comprehensive, secure, modular, scalable, multi-tenant, multi-hospital healthcare information and management platform. It should support the patient lifecycle from registration and appointments through OPD/IPD, diagnostics, medication, billing, discharge, follow-up, hospital governance, interoperability and enterprise analytics.

The platform must be useful to one independent hospital first while retaining the architecture and product boundaries needed for a customer group operating multiple hospitals, campuses, branches and departments.

### Product outcomes

1. One coherent patient identity and longitudinal record within an explicitly approved tenant boundary.
2. Connected journeys across reception, OPD, diagnostics, pharmacy, admission, IPD, discharge and billing.
3. First-class doctor identity with verified credentials and effective-dated hospital/department clinical privileges.
4. Task-oriented workspaces for each hospital role, not a generic CRUD administration application.
5. Secure, auditable, least-privilege access at tenant, hospital, facility, department, patient, encounter and workflow levels as applicable.
6. Configurable modules and workflows without customer-specific code forks.
7. Reliable financial, inventory, diagnostic and operational processes.
8. India-specific localization and interoperability built to validated standards and partner requirements.
9. Production supportability: observability, backup/restore, disaster recovery, performance, security, accessibility and documented operations.

## 2. Scope authority and change control

This roadmap adopts the full 40-module catalogue as the master feature scope. It is not restricted to the initial independent-hospital release.

- **This document** owns master delivery sequence, release boundaries, estimates and cross-module dependencies.
- **Module catalogue / feature register** owns feature-level inventory and stable feature IDs.
- **Workflow specifications** own actor steps, rules, states, permissions and exceptions.
- **ADRs** own architecture decisions and trade-offs.
- **GitHub issues** own implementation slices, dependencies, acceptance criteria and current status.
- **PRs and CI** provide implementation and verification evidence.
- Clinical, statutory, accounting, privacy and hospital-policy requirements require qualified stakeholder review. This roadmap is not clinical or legal approval.

Changes must update the feature register, impacted workflows, dependencies, estimates and acceptance criteria. Do not silently drop a module; mark it deferred, optional, not applicable to a target hospital or replaced by an explicit decision.

## 3. Status vocabulary

| Status | Meaning |
|---|---|
| Implemented — verified | Implementation exists and feature-specific automated and integrated acceptance evidence passes |
| Partial | Some implementation exists, but required behaviour, UX, permissions, tests or integrations remain |
| Planned | Approved in master scope but not started |
| Missing | Required by the target release and unavailable |
| Under validation | Hospital, clinical, statutory, privacy, security or product decision is needed |
| Deferred / optional | Retained in master scope but postponed or enabled only for suitable hospital plans |

A merged PR or a CI pass alone does not prove hospital UAT or clinical approval.

## 4. Existing implementation baseline — 2026-12-01

This is a qualitative repository-backed snapshot, not a percentage-complete claim.

| Capability | Current baseline | Remaining work |
|---|---|---|
| .NET/API foundation | Implemented foundation | Production hardening and feature completion |
| Shared API client/developer platform | Implemented foundation | Contract and integration quality gates |
| Tenant/hospital context | Partial | Approved facility hierarchy and access boundaries |
| OIDC/Keycloak | Partial | Identity lifecycle, policies and production decisions |
| Memberships/scoped roles | Partial | Complete redesign and clinical/non-clinical authority |
| Observability | Foundation exists | Trace gaps, alerting and operational acceptance |
| Patient registration | Partial | MPI, duplicate review/merge, consent and cross-site rules |
| Appointments/queue | Partial | Scheduling edge cases and integrated acceptance |
| OPD encounter | Partial foundation | Doctor workspace, diagnoses, orders and prescription |
| Doctor identity/privileges | Authorization foundation merged; onboarding and governance remain | Complete doctor onboarding UX, hospital credential workflow, role-specific clinical privilege management, positive/negative real-Keycloak acceptance and qualified clinical review |
| Patient Chart | Partial | Longitudinal permission-aware record |
| IPD | API foundation only | Request/approval, bed states, clinical/nursing UI, discharge |
| OPD billing | Basic foundation | Patient ledger, payments/refunds and approved billing documents |
| Pharmacy/LIS/RIS | Planned | Domain workflows and integrations |
| Emergency/OT/ICU/blood bank | Planned | Dedicated clinical and operational requirements |
| HR/payroll, patient app, AI, IoT | Not in core implementation | Optional/future increments |
| Local automated QA | Strong infrastructure baseline; current acceptance work open | Exact API/Web candidate positive paths, regression and manual acceptance |
| Production readiness | Not complete | Security, deployment, RTO/RPO, restore, monitoring and UAT |

**Historical Phase 0 snapshot (superseded by the current checkpoint below):** earlier on 1 December 2026, seven PRs were open across API #184/#185, Web #154, Local #64/#65 and Doc #263/#265. Those foundation items have since been merged/closed and reconciled. The current review set is API #193, Web #158, Local #71 and Doc #271, all Ready for review; older stacked API #190 and Local #67 were closed as superseded. The current exact-ref IPD acceptance is green. Main branch protection remains unverified and must be checked by a repository administrator before merges.

## 5. Master delivery phases

UX, security, accessibility, documentation and QA are continuous workstreams. Some increments can run in parallel after their domain contracts and dependencies are approved.

### Phase 0 — Stabilization and master-plan adoption

**Objective:** establish one trustworthy baseline and prevent duplicate or unsafe parallel work.

**Scope**
- Adopt this roadmap as the master plan and link it from documentation entry points.
- Reconcile open PRs, issues, previous roadmaps and feature inventory to the 40-module catalogue.
- Resolve current QA findings and validate exact API/Web/Local candidate versions together.
- Diagnose API #184 CI/Docker failure; validate API #185, Web #154, Local #64/#65, Doc #263/#265.
- Decide each open PR: merge, fix, split or close, backed by evidence.
- Identify duplicate issues, missing acceptance criteria and unowned dependencies.
- Establish feature IDs, status and traceability.

**Exit:** no unexplained release-blocking failure in the chosen baseline; every open PR has a decision; implementation status and evidence are traceable; master plan and UI reference are linked from the repository README.

### Phase 1 — Enterprise foundation and outpatient care

**Modules:** 1 Platform Administration & Multi-Tenant Management; 2 User, Identity & Access Management; 3 Patient Registration & MPI; 4 Appointment & Scheduling; 5 OPD; 8 EMR/EHR core; foundational parts of 31 Security, 32 Privacy, 36 Observability and 40 UX.

**Already present:** .NET platform, tenant context, API client, local OIDC/Keycloak, initial role/membership model, patient registration foundations, appointment/queue foundations, basic OPD encounter and basic Patient Chart history.

**To complete**
- Tenant lifecycle, tenant/hospital/facility hierarchy, configuration, module entitlements and controlled support access.
- Identity lifecycle, invitations, multi-hospital memberships, scoped assignments, MFA/SSO policy, sessions, account disable/revoke, access reviews and privileged actions.
- First-class doctor identity: individual OIDC account, verified clinician profile, credential evidence and effective-dated hospital/department/service privileges.
- Enforce active clinical privileges on encounter signing and prescription/order signing. A generic ClinicalUser role or designation is not a credential.
- Patient MPI: quick/standard registration, tenant/hospital identifiers, duplicate candidates, reviewed merge, corrections, consent, guardians/dependents and approved cross-hospital boundaries.
- Scheduling: provider availability, sessions, slot concurrency, appointment lifecycle, walk-ins, check-in, cancellation, rescheduling, reminders, waitlists and no-show tracking.
- OPD: triage/priorities, doctor queue, consultation, vitals, diagnosis, notes, investigations, referrals, prescription and follow-up.
- EMR: problems/history, allergies, medication history, documents, templates, versions, amendments, signatures and terminology strategy.
- Reception and doctor workspaces, responsive UX and accessibility.

**Exit:** an authorized staff member can complete the workflow; a verified and privileged doctor can consult and sign an outpatient prescription/order; patient identity and encounter history are preserved; reception → queue → doctor → prescription/orders → billing/pharmacy hand-off passes E2E; unlinked/pending/expired/suspended/revoked clinician contexts fail closed.

### Phase 2 — Complete clinical and inpatient operations

**Modules:** 6 IPD; 7 Emergency & Trauma; 9 Nursing; 10 OT; 11 ICU/CCU/HDU; clinical parts of 8 EMR; 15 Blood Bank & Transfusion; 27 Patient Safety & Infection Prevention; 28 Legal, Consent & Medical Records.

**To complete**
- Admission request distinct from accepted admission; authorized review/approval, priority, planned admission and rejection/cancellation reasons.
- Bed/ward/room/ICU/HDU inventory and explicit available, held/reserved, occupied, blocked, cleaning and out-of-service states.
- Admission, placement, transfer, discharge planning, clinical discharge, financial settlement and bed release as distinct transitions.
- Doctor rounds, progress notes, orders, nursing assessment/care plans/vitals, shift handover, tasks, intake/output, pain/fall/pressure injury and escalation records.
- Medication reconciliation and MAR, distinct from outpatient prescription and pharmacy dispensing.
- Emergency arrival, unknown patient, triage, urgent orders, trauma, MLC and referral/transfer.
- OT scheduling, pre-op, consent, WHO checklist, anaesthesia, operation notes, implants/consumables and recovery.
- ICU/CCU/HDU observations and clinical escalation; device integration only after validation.
- Blood donor, component, cross-match, reservation, issue, return, transfusion and reaction traceability.
- Discharge summary, DAMA/LAMA, death/birth documentation where applicable, follow-up and record amendment.
- Incidents, near misses, infection surveillance, isolation, sterilization/CSSD, biomedical waste and CAPA.

**Safety gates:** hospital-approved workflows and role matrix; no clinical privilege grants before facility governance approval; qualified clinical review for high-risk specialty functions.

**Exit:** OPD-to-IPD preserves patient identity and OPD history while creating a distinct admission; beds are transactionally and concurrently correct; clinical/nursing notes and MAR are attributable and scoped; clinical discharge and financial settlement remain separate; each emergency/OT/ICU/blood-bank increment passes domain acceptance.

### Phase 3 — Diagnostics, pharmacy, revenue cycle and supply chain

**Modules:** 12 LIS; 13 RIS/PACS; 14 Pharmacy; 17 Billing & Revenue Cycle; 20 Procurement & Inventory; selected parts of 19 Accounting and 29 Analytics.

**To complete**
- LIS catalogue/panels, orders, sample collection, barcode tracking, rejection/recollection, processing, result validation, pathologist approval, critical-result escalation, reports and amendments.
- RIS imaging orders/scheduling, modality worklists, technician workflow, report approval, DICOM/PACS integration and image retention.
- Medicine catalogue/formulary, brand/generic mapping, signed prescription validation, pharmacist intervention, partial dispensing, substitution controls, batch/expiry/FEFO, returns, transfers and dispense history.
- OPD/IPD/emergency/procedure/diagnostic/pharmacy/room/consumable charge capture.
- Patient ledger, estimates, invoices, deposits/advances, discounts and approvals, cash/card/UPI/bank payments, partial settlements, refunds, credit/debit notes, reconciliation and audit.
- Hospital/department/service pricing, packages, corporate and negotiated rates.
- GST/statutory treatment only after qualified accounting/legal validation; operational receipts must not be misrepresented as statutory tax invoices.
- Procurement: requisition, vendor quotation, purchase order, approvals, goods receipt, inspection, batch/serial tracking, stock movements, audits, expiry, returns, wastage and valuation.
- Insurance/TPA provider and plan, eligibility, preauthorization, documentation, claims, queries/resubmission, rejection, settlement and receivables. Government scheme workflows need current scheme/partner validation.
- Accounting integration or an appropriately scoped ledger; basic collections are not a general ledger.

**Exit:** signed orders reach the correct worklists and return traceable results/dispense states; stock is batch-aware and reconciled; ledger entries reconcile to source transactions; billing/refunds/exports pass accounting review.

### Phase 4 — Enterprise administration, governance and hospital operations

**Modules:** 15 Blood Bank (if not completed); 16 Specialty & Allied Healthcare; 18 Insurance/TPA/Government Schemes; 19 Accounting; 21 Facilities & Asset Management; 22 HR & Payroll; 26 Quality/NABH; 27 Patient Safety; 28 Legal/Consent; 29 enterprise analytics; 33 Workflow Automation; 34 Document & Template Management; 35 Subscription & Commercial Management.

**To complete**
- Specialty services: physiotherapy, dialysis, endoscopy, cardiology, MCH, vaccination, oncology and other validated workflows.
- Accounting: chart of accounts, AP/AR, journals, vouchers, bank reconciliation, cash/petty cash, cost centres, budgets, fixed assets and ERP integration.
- Facilities/asset registry, biomedical maintenance, calibration, warranties, utilities, oxygen/HVAC, generator, fire safety, housekeeping and inspections.
- Optional HR: employee master, recruitment, onboarding, shifts, attendance, leave, payroll, statutory payroll, training, competency, credential expiry and workforce planning. HR/payroll remains outside the first independent-hospital core unless explicitly approved.
- NABH readiness: policies/SOPs, acknowledgement, internal audits, findings, non-conformities, CAPA, indicators and evidence. This is readiness support, not accreditation certification.
- Consent lifecycle, guardian consent, treatment/procedure/surgery/anaesthesia/blood/telemedicine consent, withdrawal, MLC, record release/correction/retention/hold.
- Workflow engine: tasks, approvals, conditions, escalations, SLAs and versioned history.
- Document/template repository, approved templates, branding, localization, versioning and access control.
- HeapCare SaaS subscriptions, entitlements, usage, invoices, renewals, grace periods, upgrades/downgrades and tenant offboarding/export. This is distinct from hospital patient billing.
- Advanced permission-aware dashboards, drill-down, scheduled exports and data governance.

**Exit:** multi-hospital customers can operate centralized/local responsibilities; financial/workforce/asset/quality/document processes are auditable; optional modules are enabled per customer without schema forks or data leakage.

### Phase 5 — Patient engagement and healthcare ecosystem

**Modules:** 23 Patient Portal & Mobile; 24 Patient Communication & CRM; 25 Telemedicine; 30 Healthcare Integration & Interoperability; 33 Workflow Automation; 34 Document & Template; 40 Multilingual/Accessibility/UX.

**To complete**
- Patient/guardian account, secure identity linking, appointments, permitted prescriptions/reports/discharge summaries, bill/payment history, consent and secure sharing.
- Mobile apps after stable web delivery and security approval.
- SMS/email/WhatsApp Business/in-app adapters with consent/preferences, templates, delivery status, retry and communication history.
- Telemedicine scheduling, consent, audio/video/chat, consultation documentation, payments and follow-up, subject to validated clinical policy.
- ABDM/ABHA, HFR/HPR, HIP/HIU and consent-based exchange against current guidance and conformance requirements.
- FHIR R4, HL7 v2, DICOM and partner contracts; API versioning, OAuth/OIDC, webhooks, retries, dead-letter/replay, idempotency, tracing and integration registry.
- Tenant/hospital connectors and sandbox environments.
- English/Hindi/Marathi and additional languages; localized formats and approved regional-language templates.
- WCAG 2.2 AA target, screen readers, keyboard-only, contrast, zoom/reflow, responsive and inclusive forms.

**Exit:** patients access only self/delegated records; communication/integration is consent-aware, secure, observable and recoverable; external conformance and manual accessibility tests pass.

### Phase 6 — Advanced intelligence and smart hospital

**Modules:** 29 advanced Analytics; 38 AI-Assisted Healthcare Operations; 39 Smart Hospital & IoT; advanced 33 Workflow Automation.

**To complete**
- Governed data warehouse and cross-hospital reporting.
- Forecasting for appointments/no-shows, beds, inventory, demand, capacity and revenue.
- Authorized natural-language report generation and staff assistant.
- AI-assisted documentation, summaries, coding suggestions and abnormal-result highlighting with provenance, confidence, audit and human review.
- Medical-device/vitals integration, smart beds, pumps, ventilators, lab equipment, nurse call, cold-chain, oxygen/energy and asset tracking.
- Device registry, secure ingestion, patient matching, data quality, alerting, disconnect detection and audit.
- Model governance, evaluation, drift monitoring, prompt/output audit and fail-safe modes.

**Safety gates:** AI must not autonomously diagnose, prescribe or triage; clinically significant suggestions require qualified human review. Device integration needs reliability, patient matching, security and safety assessment.

### Phase 7 — Production, security, privacy and operational readiness

**Cross-cutting:** 31 Security; 32 Privacy & Data Governance; 36 System Administration/Observability; 37 Backup/DR/Business Continuity; and all product-wide engineering requirements.

**To complete**
- Threat model, security review, SBOM/dependency and vulnerability management, penetration testing and incident response.
- Tenant/hospital/department/patient-scope tests, least privilege, segregation of duties, break-glass reason/audit, sensitive records, export/print control, session timeout and key management.
- Privacy classification, purpose-bound access, consent, minimization, retention, archive/deletion, portability/correction, de-identification/pseudonymization and breach response. Validate DPDP obligations with counsel; do not claim compliance without assessment.
- Encryption in transit/at rest and secrets/key lifecycle/rotation.
- Logs/traces/metrics, database/infrastructure/API/job/queue/integration monitoring, alerts, uptime and capacity.
- Encrypted/offsite backups, PITR/WAL where selected, integrity verification, restore tests, RTO/RPO and DR drills.
- Transaction integrity, concurrency, idempotency, retry/replay, error handling and API versioning.
- Unit/integration/contract/tenant-security/E2E/performance/accessibility/migration tests.
- CI/CD, staged rollout, rollback, feature flags, release monitoring, runbooks and user/admin/technical/operations docs.
- Hospital UAT, training, support, migration rehearsal and go-live readiness.

**Exit:** critical/high release blockers are resolved or explicitly risk-accepted; restore/DR objectives have evidence; security/privacy/performance/accessibility/UAT/operations sign-off exists.

## 6. Master module-to-phase traceability

Each of the 40 catalogue modules maps to a primary phase. Foundations or later extensions may appear in other phases.

| # | Master module | Primary phase |
|---:|---|---|
| 1 | Platform Administration & Multi-Tenant Management | 1 |
| 2 | User, Identity & Access Management | 1 |
| 3 | Patient Registration & MPI | 1 |
| 4 | Appointment & Scheduling Management | 1 |
| 5 | OPD Management | 1 |
| 6 | IPD Management | 2 |
| 7 | Emergency & Trauma Management | 2 |
| 8 | EMR/EHR | 1–2 |
| 9 | Nursing Management | 2 |
| 10 | OT Management | 2 |
| 11 | ICU/CCU/HDU Management | 2 |
| 12 | Laboratory Information System | 3 |
| 13 | Radiology Information System & PACS | 3 |
| 14 | Pharmacy Management | 3 |
| 15 | Blood Bank & Transfusion Management | 2–4 |
| 16 | Specialty & Allied Healthcare Management | 4 |
| 17 | Billing & Revenue Cycle Management | 3 |
| 18 | Insurance, TPA & Government Schemes | 4 |
| 19 | Accounting & Financial Management | 4 |
| 20 | Procurement & Inventory Management | 3 |
| 21 | Hospital Facilities & Asset Management | 4 |
| 22 | Human Resources & Payroll | 4 (optional) |
| 23 | Patient Portal & Mobile Application | 5 |
| 24 | Patient Communication & Relationship Management | 5 |
| 25 | Telemedicine & Virtual Care | 5 |
| 26 | Quality Management & NABH Readiness | 4 |
| 27 | Patient Safety & Infection Prevention | 2–4 |
| 28 | Legal, Consent & Medical Records Management | 2–4 |
| 29 | Analytics, Dashboards & Reporting | 1 basic; 4 enterprise; 6 advanced |
| 30 | Healthcare Integration & Interoperability | 5 |
| 31 | Security & Access Management | 1 foundation; 7 hardening |
| 32 | Privacy & Data Governance | 1 foundation; 7 governance |
| 33 | Workflow & Automation Engine | 4–6 |
| 34 | Document & Template Management | 4–5 |
| 35 | Subscription & Commercial Management | 4 (HeapCare SaaS back office) |
| 36 | System Administration & Observability | 1 foundation; 7 production |
| 37 | Backup, DR & Business Continuity | 7 |
| 38 | AI-Assisted Healthcare Operations | 6 |
| 39 | Smart Hospital & IoT Integration | 6 |
| 40 | Multilingual, Accessibility & UX | 1–7 continuous |

## 7. First independent-hospital release

The first release is a deliberate subset of the full master scope:

- Tenant/hospital setup and secure identity/roles.
- Patient registration, search, identity resolution, appointment and walk-in.
- Reception queue and triage foundation.
- Verified doctor identity and OPD consultation with signed clinical notes/diagnosis/prescription.
- Basic diagnostics order/result hand-off.
- IPD admission request/approval, beds/wards, doctor/nursing essentials, transfer and discharge.
- Core pharmacy dispensing and stock/batch/expiry.
- Patient-wise ledger, OPD/IPD charges, payment, receipt and approved refund/adjustment controls.
- Essential operational dashboards and reports.
- Audit, privacy, observability, backup/restore and usable responsive UX.

Emergency, OT, ICU, blood bank, advanced LIS/RIS, insurance, accounting, HR/payroll, patient app, telemedicine, advanced analytics, AI and IoT stay in the master scope but are not all mandatory for the first independent-hospital pilot.

## 8. Rough delivery estimates

Planning ranges as of 2026-12-01; not commitments. Re-estimate after Phase 0 and after each phase using actual feature sizing and throughput.

| Phase | Focused-team elapsed range | Main uncertainty |
|---|---:|---|
| 0 | 2–4 weeks | Existing CI/QA defects and review findings |
| 1 | 10–16 weeks | Doctor authorization, MPI and full OPD |
| 2 | 16–26 weeks | Hospital policy and clinical validation |
| 3 | 16–24 weeks | LIS/RIS/vendor, financial and stock rules |
| 4 | 16–24 weeks | Accounting, insurance, NABH and HR scope |
| 5 | 12–20 weeks | External partners, ABDM, mobile and telemedicine |
| 6 | 12–24 weeks | Data quality, model safety and device vendors |
| 7 | 8–12 weeks | Hosting, security, RTO/RPO and pilot sign-off |

The phase ranges overlap; summing them is not a calendar forecast.

| Capacity scenario | First independent-hospital core pilot | Broad enterprise HIMS scope |
|---|---|---|
| 4–6 experienced full-time engineers, product owner and clinical/hospital reviewers | Roughly 6–9 months (Jun–Sep 2027) | Roughly 18–30 months (Jun 2028–Jun 2029) |
| 1 primary engineer with AI assistance and part-time review | Roughly 12–18 months (Dec 2027–Jun 2028) | Roughly 30–48+ months (Jun 2029–Dec 2030+) |

**Planning baseline:** use the one-primary-engineer scenario until more engineering capacity is explicitly available. AI assistance can accelerate implementation, tests and documentation, but does not replace review, clinical validation, hospital UAT, vendor onboarding, security assessment or operational ownership.

Estimates exclude unknown vendor lead times, customer-specific data migration, statutory certification cycles and major scope changes. AI/IoT, specialty operations and optional HR/payroll can extend the long tail. Phase 0 confidence is medium; Phase 1 medium-low; Phases 2–5 low; Phase 6 very low; Phase 7 low until hosting, pilot and recovery targets are agreed.

## 9. Execution governance

1. **One feature register:** stable IDs (for example HC-OPD-001) link module, requirements, workflow, ADR, code, tests, issue and evidence.
2. **Vertical slices:** API + data + UI + authorization + audit + tests + docs ship together for a user-visible workflow.
3. **Role-first UX:** every role gets a daily task workspace; user admin is not the product's main experience.
4. **No unsafe placeholder access:** clinical permissions require approved credential/privilege policy.
5. **Patient continuity:** one approved identity, separate linked encounters/admissions/episodes, no silent prescription-to-MAR conversion.
6. **Financial correctness:** source charges and payments are auditable; clinical discharge and financial settlement are separate.
7. **Module boundaries:** modules own domain rules, writes, authorization and audit; use explicit contracts/events where justified; do not add services/brokers simply because there are many modules.
8. **Feature entitlements:** enable modules per tenant/hospital without schema forks or data leakage.
9. **Continuous UX/accessibility:** validate with reception, doctors, nursing, billing, pharmacy and diagnostics users.
10. **No unsupported compliance claim:** ABDM, DPDP, NABH, GST and clinical safety require specific review and conformance evidence.

### Definition of done

A feature is not implemented until it has: stable feature ID; actors/workflow/exceptions; approved permissions and data scope; testable acceptance; migration and compatibility notes; API contract/errors; UI with loading/empty/error/success states; audit/observability; applicable unit/integration/contract/security/tenant/E2E tests; integrated Local acceptance against exact candidate refs; accessibility checks; updated user/admin/technical docs; and required product/clinical/operational approval.

## 10. Immediate execution backlog

### Current execution checkpoint — 2 December 2026

- **Merged foundations:** API #189 (shared clinical privilege authorization), API #188 (OPD e-prescription API), Web #157 (encounter-bound prescription composer), Local #70 (exact-ref real-Keycloak prescription acceptance), API #184/#185, Web #154/#156 and the canonical Doc roadmap/specification PRs.
- **Current API candidate:** API #193 current head `798c72b141186c94e06a33d8ff5b6fa499a2e6b4` implements signed-encounter admission requests, reasoned approval/rejection, requester cancellation while Pending, immutable decision/audit history and idempotent linked admission creation without bed placement. Exact API CI passed 36 unit + 314 integration tests, PostgreSQL migration rehearsal and Docker integration, including the new coordinator rejection/no-admission integration test.
- **Current Local candidate:** Local #71 cancellation/rejection-enabled exact-ref acceptance passed on Local `1884aef3725f9b1ceda02dbd3250761b16f26c3a`, API #193 `798c72b141186c94e06a33d8ff5b6fa499a2e6b4` and Web #159 `7cda016f31024d3f6d79a02819e8f10db3cbc613`. Push [#46668028080](https://github.com/HeapCare/HeapCare.Local/actions/runs/46668028080) and PR-triggered [#46668043237](https://github.com/HeapCare/HeapCare.Local/actions/runs/46668043237) both passed both jobs. Verified nine-service Compose/telemetry, persisted real-Keycloak tenancy, PostgreSQL logical backup/restore, 18 Chromium, 6 Firefox and 6 WebKit tests, run-specific PASSED IPD/e-prescription notes, HTML reports/screenshots and cleanup. Browser tests verified signed-encounter request, reason-required requester cancellation, resubmission with a different ID, separate Hospital coordinator approval, PatientRegistrar future-slot appointment booking and HospitalAdmin role-revoke keyboard focus after enablement. The rejection path is also covered by API's 314 integration tests and Web's component test. Artifact [heapcare-real-oidc-qa-46668028080](https://github.com/HeapCare/HeapCare.Local/actions/runs/46668028080/artifacts/15501125901) contains the reports and evidence.
- **Current Web test fix:** Web #158 build/test and Firefox/WebKit browser checks passed, and the exact candidate commit passed in Local #71's full Chromium/Firefox/WebKit run. It is Ready for review and remains unmerged pending final review.
- **Current Web IPD candidate:** Web #159 exact head `7cda016f31024d3f6d79a02819e8f10db3cbc613` adds doctor request panel, patient identity confirmation, reason-required requester cancellation/resubmission, permission-gated admission desk and reason-gated approve/reject controls. Exact build/test, component tests, Docker/CSP, Chromium, Firefox and WebKit passed. The new reject component test proves a mandatory reason and no inpatient-episode success state; the role-revoke keyboard focus test now waits for its button to become enabled without weakening the focus assertion. Local #71 validates this exact Web head with API #193.
- **Patient-context switch safety:** Web #161 clears the previous patient identity, visit history, encounter note and related form state immediately when switching queue entries, refreshing the queue or changing department/date context. It invalidates pending history responses and shows encounter-open failures outside the cleared patient panel. Regression coverage verifies that a failed second encounter load does not leave the prior patient visible. Exact head `6b93ed2d79637142086dc19af47c096ec1cfd0b3` passed Web CI run [#46778494027](https://github.com/HeapCare/HeapCare.Web/actions/runs/46778494027): build/unit/browser/Docker smoke plus Firefox and WebKit accessibility smoke. [Web PR #161](https://github.com/HeapCare/HeapCare.Web/pull/161) is Ready for review, open and unmerged.
- **Clinician governance candidate:** API #194 exact head `41e09ea7fc4977dd317d44646d077f627d50e99f` passed API CI, Docker and PostgreSQL migration checks. Combined API #195 is now rebased onto current IPD API #193 head `798c72b141186c94e06a33d8ff5b6fa499a2e6b4` at clean head `20d1af0e298b88e2ce805636466cf360305f339e` (one ahead/zero behind). Exact API CI [#46780661674](https://github.com/HeapCare/HeapCare.Api/actions/runs/46780661674) passed build, EF model-drift detection, 36 unit + 316 integration tests, zero failures. Web #160 exact head `7df54c131174b96acc77266811ed87ff9f3c6470` passed 219 unit/component tests, production build, Docker smoke and browser/accessibility checks. Local #72 is repinned to the clean API #195 SHA and Web #160; exact-ref acceptance is queued/running on Local head `09b30e68ec5a6b4899bc47a6c8bdda5a5d83fede` [#46781485491](https://github.com/HeapCare/HeapCare.Local/actions/runs/46781485491). Prior Local push #46780184856 passed on the previous API #195 head with nine services, Keycloak multi-tenant workflows, PostgreSQL backup/restore, 22 Chromium, 6 Firefox and 6 WebKit; artifact [15556862865](https://github.com/HeapCare/HeapCare.Local/actions/runs/46780184856/artifacts/15556862865). Local PR mirror [#46780193041](https://github.com/HeapCare/HeapCare.Local/actions/runs/46780193041) remains in progress on the previous Local head. The final acceptance must be green on the repinned API SHA before making Local #72 or the combined integration PR Ready. All PRs remain open/draft and unmerged; do not activate clinical policy or baseline-role grants.
- **Mainline safety:** no product PR is to be merged on stale feature-branch evidence. Preserve the five baseline system roles without IPD grants. Branch-protection reads for API/Web/Local `main` returned 403 through both connected GitHub identities; visible repository ruleset lists were empty, which does not establish the state of classic branch protection. Keep protection state and required status/review rules as an explicit repository-admin verification gate; do not assert it is enabled or disabled.
- **Scope maturity:** the feature register has 40 module rows and 11 atomic feature rows so far. Current module labels are 13 Partial, 25 Planned and 2 Deferred / optional. No broad module group is marked Implemented — verified. Continue atomic decomposition; do not claim a 40-module completion percentage.

### Next execution order

1. **P0-A — review and close the OPD/IPD + governance vertical slices:** API #193 head `798c72b141186c94e06a33d8ff5b6fa499a2e6b4` passed 36 unit + 314 integration tests, PostgreSQL migration rehearsal and Docker checks; Web #159 exact head `7cda016f31024d3f6d79a02819e8f10db3cbc613` passed Web CI/accessibility checks; Local #71 exact head `1884aef3725f9b1ceda02dbd3250761b16f26c3a` passed push #46668028080 and PR mirror #46668043237 with real Keycloak and browser acceptance. Web #161 patient-context safety PR passed exact CI #46778494027 and is Ready for review. API #194 is Ready for review. The combined API #195 clean rebase `20d1af0e298b88e2ce805636466cf360305f339e` is ahead 1/behind 0 of API #193, with exact API CI #46780661674 (36 unit + 316 integration, zero failures) and PostgreSQL migration rehearsal #46781443743 passed. Local #72 has been repinned to the new API SHA and Web #160; its exact-ref Local push #46781485491 and PR mirror #46781495317 are running on Local `09b30e68ec5a6b4899bc47a6c8bdda5a5d83fede`. Prior Local #72 push #46780184856 passed on the earlier API #195 head with 22 Chromium, 6 Firefox and 6 WebKit and artifact [15556862865](https://github.com/HeapCare/HeapCare.Local/actions/runs/46780184856/artifacts/15556862865). Review API #193/#194/#195, Web #158/#159/#160/#161, Local #71/#72 and Doc #271 in dependency order. Keep baseline grants unchanged; do not merge until the branch-protection/admin gate and required reviews are verified.
2. **P0-B — finish the doctor-facing journey:** verified doctor onboarding, patient/queue context, encounter create/resume, note, structured diagnosis, prescription draft/sign/cancel/reissue and patient-chart context. Validate the complete browser journey against real Keycloak and PostgreSQL.
3. **P0-C — deliver the IPD operational workspace:** admission request review/approval, admission desk, ward/room/bed visibility and safe bed assignment/transfer; then nursing assessment, observations, handover and MAR as separate reviewed workflows. Add discharge only after hospital policy and role-matrix approval.
4. **P1-A — complete the independent-hospital operational core:** patient identity/duplicate lifecycle, full appointment/scheduling/no-show, OPD completion, basic diagnostics orders/results, pharmacy acknowledgement/dispensing/stock, patient ledger, OPD/IPD charges, payment/receipt/refund controls and core reports.
5. **P1-B — make role-based UX usable:** validate daily workspaces with reception, doctors, nursing, billing, pharmacy and diagnostics users; close responsive, keyboard, screen-reader and WCAG 2.2 AA gaps. Preserve screenshots and exact test evidence.
6. **P1-C — expand the feature register:** decompose every one of the 40 modules into atomic feature IDs with actor, workflow, permission, data scope, API/DB/UI, audit, acceptance, tests, dependency and evidence. Retain all optional/deferred modules in scope.
7. **P1-D — production-readiness track:** security/privacy assessment, penetration testing, encrypted/offsite backup, PITR/restore and DR drills, RTO/RPO, alerting/runbooks, performance/concurrency, hospital UAT, training, support and go-live sign-offs. Do not treat CI smoke tests as production DR or compliance certification.

## 11. Related documents

- [Master feature register](feature-register.md)
- [Product Blueprint v1](blueprint-v1.md)
- [Hospital Module Catalogue](module-catalogue.md)
- [Current delivery roadmap](roadmap.md)
- [Requirements lifecycle](requirements-lifecycle.md)
- [Doctor workflow](workflows/doctor-login-consultation-and-prescribing.md)
- [OPD-to-IPD continuity](workflows/opd-to-ipd-patient-care-continuity.md)
- [Enterprise UI reference wireframes](design/enterprise-ui-reference-wireframes.md)

---

**Master-plan rule:** all 40 modules remain in HeapCare's long-term product scope. Delivery order, release subset and estimates may be refined with evidence, but a module cannot disappear without an explicit product-owner decision.
