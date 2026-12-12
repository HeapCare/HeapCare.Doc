# HeapCare Enterprise Master Product Roadmap

**Document status:** Product-owner accepted master scope; estimates are planning ranges, not commitments  
**Version:** 1.0 | **Initial baseline:** 2026-12-02 | **Current update:** 2026-12-09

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

## 4. Existing implementation baseline — 2026-12-02

This is a qualitative repository-backed snapshot, not a percentage-complete claim.

| Capability | Current baseline | Remaining work |
|---|---|---|
| .NET/API foundation | Implemented foundation | Production hardening and feature completion |
| Shared API client/developer platform | Implemented foundation | Contract and integration quality gates |
| Tenant/hospital context | Partial | Option C target model approved; additive CareFacility / FacilitySite persistence and tenant-scoped registry merged. Site scope inheritance, patient-sharing and detailed operational policies remain subject to hospital/security/privacy approval |
| OIDC/Keycloak | Partial | Identity lifecycle, policies and production decisions |
| Memberships/scoped roles | Partial | Complete redesign and clinical/non-clinical authority |
| Observability | Foundation exists | Trace gaps, alerting and operational acceptance |
| Patient registration | Partial | MPI, duplicate review/merge, consent and cross-site rules |
| Appointments/queue | Partial | Scheduling edge cases and integrated acceptance |
| OPD encounter | Partial foundation | Doctor workspace, structured diagnosis, orders and complete clinical journey; patient history now includes a server-authorized minimal signed-note endpoint, with the UI merge and integrated Local rerun still pending |
| Doctor identity/privileges | Authorization and Staff governance workspace merged; real-Keycloak Local acceptance passed | Complete onboarding UX and credential evidence SOP; hospital-approved governance/role policy, positive/negative end-to-end doctor journey and qualified clinical review |
| Patient Chart | Partial | Longitudinal permission-aware record; metadata timeline and minimized composite-authorized historical signed-note read are merged. Full longitudinal record and clinical workflow approvals remain |
| IPD | OPD-linked request/approval API and doctor/coordinator UI merged; exact Local acceptance passed on the earlier merged refs | Bed states/readiness, bed lifecycle, nursing/MAR, safe assignment/transfer UX and discharge only after hospital policy |
| OPD billing | Basic foundation | Patient ledger, payments/refunds and approved billing documents |
| Pharmacy/LIS/RIS | Planned | Domain workflows and integrations |
| Emergency/OT/ICU/blood bank | Planned | Dedicated clinical and operational requirements |
| HR/payroll, patient app, AI, IoT | Not in core implementation | Optional/future increments |
| Local automated QA | Nine-service real-Keycloak/PostgreSQL exact-head acceptance passed for FacilitySite administration and the Tenant/Hospital context correction; latest post-merge mainline run is in progress | Complete newest-mainline acceptance; hospital UAT/manual clinical acceptance, qualified accessibility review and production DR remain separate |
| Production readiness | Not complete | Security, deployment, RTO/RPO, restore, monitoring and UAT |

**Historical Phase 0 snapshot (superseded by the current checkpoint below):** earlier on 1 December 2026, seven PRs were open across API #184/#185, Web #154, Local #64/#65 and Doc #263/#265. Those foundation items have since been merged/closed and reconciled. The current review set is API #193, Web #158, Local #71 and Doc #271, all Ready for review; older stacked API #190 and Local #67 were closed as superseded. The current exact-ref IPD acceptance is green. Main branch protection remains unverified and must be checked by a repository administrator before merges.

## Latest verified delivery checkpoint — 9 December 2026

This checkpoint supplements the historical 2 December baseline below. The 40-module status remains **13 Partial, 25 Planned and 2 Deferred / optional across 108 atomic feature rows** as recorded in the current feature register. These counts are maturity labels, not a completion percentage.

- **Facility / site model:** API #218 and #220, Web #298, Local #115 and #117 are merged. The additive CareFacility / FacilitySite compatibility model, tenant-owned physical-site registry, and first non-primary operating-facility association are implemented. Exact API/Web CI and Local real-Keycloak/PostgreSQL acceptance passed; Local post-merge mainline [#48263900335](https://github.com/HeapCare/HeapCare.Local/actions/runs/48263900335) passed. Existing HospitalId contracts remain intact. FacilitySite scope inheritance, patient sharing, primary-site reassignment and delete behavior were not enabled.
- **Organization and operating context:** Web #299 and Local #118 are merged. The signed-in shell identifies Tenant as the active organization and separately names Hospital and Department. Exact Web CI [#48266677307](https://github.com/HeapCare/HeapCare.Web/actions/runs/48266677307) and Local nine-service real-Keycloak acceptance [#48266969097](https://github.com/HeapCare/HeapCare.Local/actions/runs/48266969097) passed. Web post-merge mainline [#48269165668](https://github.com/HeapCare/HeapCare.Web/actions/runs/48269165668) passed all jobs. Local post-merge mainline [#48269184824](https://github.com/HeapCare/HeapCare.Local/actions/runs/48269184824) passed the nine-service stack, real-Keycloak multi-tenant persistence, PostgreSQL backup/restore, Chromium PKCE, six-role Firefox/WebKit, OPD journey regression, PASSED QA notes, artifact upload and isolated cleanup. Evidence artifact [#16267036675](https://github.com/HeapCare/HeapCare.Local/actions/runs/48269184824/artifacts/16267036675).
- **OPD worklist scope clarity:** Web #300 merged as `637142b189b43192fff1d56038ed982bd3c888d8`; Clinical journey wording now identifies the queue as a **department worklist** and explicitly states that it is scoped by department/date, not personal clinician assignment. Unit tests, broader ClinicalWorkspace journey regression, real-Keycloak ClinicalUser assertion, Chromium E2E, Docker/CSP, Firefox and WebKit all passed on the exact Web head; Web post-merge mainline [#48273701469](https://github.com/HeapCare/HeapCare.Web/actions/runs/48273701469) passed. Local #119 merged as `dcb719ab4a8cf6cea4067419dbc32d16026613c3`; exact nine-service acceptance [#48273216133](https://github.com/HeapCare/HeapCare.Local/actions/runs/48273216133) passed the worklist guard, Compose stack, real-Keycloak multi-tenant identity persistence, PostgreSQL backup/restore, Chromium Authorization Code + PKCE and six-role Firefox/WebKit. Evidence artifact [#16268687644](https://github.com/HeapCare/HeapCare.Local/actions/runs/48273216133/artifacts/16268687644). Local post-merge mainline [#48274689361](https://github.com/HeapCare/HeapCare.Local/actions/runs/48274689361) is still running at the time of this update; do not record it as passed until the final workflow conclusion is green. This is a UI terminology and guidance correction only; no clinician assignment, queue, patient identity, permission, role, authorization or clinical lifecycle behavior changed.
- **Repository governance:** GitHub branch objects report `protected: false` for `main` in HeapCare.Api, HeapCare.Web, HeapCare.Local and HeapCare.Doc. The connected integration cannot inspect organization/repository ruleset administration (HTTP 403), so the effective ruleset/bypass state is not verified. Repository administrators must enforce and verify required PR review, CI status checks, force-push/deletion restrictions and emergency bypass policy. Green CI and successful merges are not evidence of branch protection.
- **Safety / approval boundaries:** No clinical role grants, FacilitySite scope inheritance, cross-hospital patient sharing, primary-site reassignment, IPD discharge policy or automatic billing side effects were introduced by these slices. Moderated hospital-user UAT, native assistive-technology testing, qualified WCAG 2.2 AA review, external finance/privacy review and production DR/go-live sign-offs remain separate gates.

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

### Prior implementation checkpoint — 2 December 2026 (superseded by latest acceptance checkpoint below)

- **OPD/IPD request and approval mainline:** API #193 merged as 955885fcb3946c1b601c146359a6233386ec4845; Web #163 merged as eb20786d3e6714986b89765ba4f4bd0e9927479e; Local #71 merged as 68c1b9dae5d9be3b927be822e226b9ef1e6b8737. The mainline supports signed-encounter admission requests, reasoned approve/reject, requester cancel/resubmit, separate coordinator admission desk, idempotent episode creation and no automatic bed placement. Dedicated IPD request/approval permissions remain absent from baseline system roles; hospital-approved requester/reviewer policy is still required.
- **Clinician governance mainline:** API #196 merged as 68d2d09977d01930e4cc9bf0ca82f44641c1a8c1; Web #160 merged as 418048630e9c3e9113b4ede543db5a7acb0b5bf6; Local #73 merged as 2eb05126d2261ade65cc4a67d1700ef24aae7d5b. Includes governed identity/credential/privilege permissions, custom-role delegation boundaries and Staff governance workspace. Local #46783991203 passed real-Keycloak dual-control acceptance, 22 Chromium, 6 Firefox, 6 WebKit and PostgreSQL restore; artifact [15558112246](https://github.com/HeapCare/HeapCare.Local/actions/runs/46783991203/artifacts/15558112246). No baseline role gains clinical signing or IPD approval permissions.
- **Patient-context safety:** Web #161 merged. It clears prior patient identity, history and note state on encounter/queue/department/date/session context changes, invalidates late history responses and preserves encounter-open errors. Exact CI [#46778494027](https://github.com/HeapCare/HeapCare.Web/actions/runs/46778494027) passed.
- **Historical signed-note API and UI:** API #197 merged at 46fdd6237f55338efbce8fa89a2c898afdb0100d; Web #164 merged at fa6694e6d32a7697004049f3d0a9b36878c28df1. The endpoint requires identity-read and encounter-read together on the same active assignment, checks hospital/patient/department scope, returns only Signed/Closed notes and minimizes the payload to exclude patient, queue and clinician identity keys. API exact-head Release build passed 36 unit + 317 integration tests, Docker integration and PostgreSQL migration rehearsal. Web exact-head CI passed 30 test files / 235 tests, 25 E2E, Docker/CSP and Firefox/WebKit accessibility.
- **Single-owner admission panel:** Web #165/#166 explored per-instance lease handling but did not resolve the full-app duplicate mount. Web #167 removed the lease, and Local #74 still reproduced three admission panels. Web #168 then moved ownership to the application shell: ClinicalWorkspace reports a context only after the selected hospital patient is identity-confirmed and the encounter is Signed/Closed; App rechecks tenant, hospital, permission and session and renders the panel once. Web #168 merged at 75a9294d01d489c79aed0afbcaf9a018b57d2227; exact CI passed 30 test files / 238 tests, 25 browser E2E, Docker/CSP and Firefox/WebKit accessibility.
- **Final merged-mainline Local acceptance:** Local #74 merged at a25737360d7fc5ac8bfbe273ca51640c8aec2c2e. Exact Local PR run [#46799144176](https://github.com/HeapCare/HeapCare.Local/actions/runs/46799144176) and push run [#46799137753](https://github.com/HeapCare/HeapCare.Local/actions/runs/46799137753) both passed against API #197 46fdd6237f55338efbce8fa89a2c898afdb0100d and Web #168 75a9294d01d489c79aed0afbcaf9a018b57d2227. Verified nine-service Compose, real Keycloak persisted multi-tenant workflows, PostgreSQL logical backup/restore of 48 application tables with matching row counts, 24 Chromium, 6 Firefox and 6 WebKit tests, run-specific PASSED QA/IPD notes, screenshots, HTML reports and cleanup. Artifacts: PR [15565961805](https://github.com/HeapCare/HeapCare.Local/actions/runs/46799144176/artifacts/15565961805), push [15566480791](https://github.com/HeapCare/HeapCare.Local/actions/runs/46799137753/artifacts/15566480791).
- **Mainline merge queue:** API #193/#196/#197, Web #158/#160/#161/#163/#164/#165/#166/#167/#168, Local #71/#73/#74 and Doc #271/#272 are merged. The latest IPD/governance/historical-note integration queue is closed. Earlier failing Local runs (#46789500237, #46792379757, #46794732576, #46796926241/#46796933714) remain historical regression evidence; the issue was not masked by changing selectors—the app-level single-owner fix in Web #168 was followed by successful Local #74 PR and push runs.
- **Main branch governance:** branch-protection reads for API/Web/Local main remain inaccessible to the connected GitHub integration (403). Visible ruleset listings were empty but do not determine classic branch-protection state. A repository administrator must verify/enable required PR review and status-check rules; do not assert the protection state from the available data.
- **Scope maturity:** the feature register covers all 40 modules, with 13 Partial, 25 Planned and 2 Deferred / optional module labels. Atomic feature rows increase from 12 to 13 with the structured-diagnosis work item. These are maturity labels, not completion percentages. Continue atomic decomposition; do not claim a 40-module completion percentage.
### Next execution order

1. **P0-B — finish the doctor-facing consultation journey:** structured diagnosis capture/search/catalogue, verified doctor onboarding and credential evidence governance, encounter create/resume/note/sign, prescription draft/sign/cancel/reissue and complete Patient Chart context. Begin with diagnosis terminology and data-governance decisions; do not seed unsupported diagnosis codes or auto-select a diagnosis.
2. **P0-C — deliver the IPD operational workspace:** admission request/approval is merged. Next deliver ward/room/bed visibility and safe bed assignment/transfer; then nursing assessment, observations, handover and MAR as separately reviewed workflows. Add discharge only after hospital policy and role-matrix approval.
3. **P1-A — complete the independent-hospital operational core:** patient identity/duplicate lifecycle, full appointment/scheduling/no-show, OPD completion, basic diagnostics orders/results, pharmacy acknowledgement/dispensing/stock, patient ledger, IPD/other charges, payment/receipt/refund controls and core reports.
4. **P1-B — make role-based UX usable:** validate daily workspaces with reception, doctors, nursing, billing, pharmacy and diagnostics users; close responsive, keyboard, screen-reader and WCAG 2.2 AA gaps. Preserve screenshots and exact test evidence.
5. **P1-C — expand the feature register:** decompose every one of the 40 modules into atomic feature IDs with actor, workflow, permission, data scope, API/DB/UI, audit, acceptance, tests, dependency and evidence. Retain all optional/deferred modules in scope.
6. **P1-D — production-readiness track:** security/privacy assessment, penetration testing, encrypted/offsite backup, PITR/restore and DR drills, RTO/RPO, alerting/runbooks, performance/concurrency, hospital UAT, training, support and go-live sign-offs. Do not treat CI smoke tests as production DR or compliance certification.

### Latest post-merge acceptance checkpoint — 2 December 2026

- **IPD authorization and occupancy board:** API #201 same-assignment authorization hardening and API #204 read-only bed occupancy endpoint are merged to API main `873204e3aa6421f9290f2c564ba927fc60a4dd7b`. Web #184 read-only occupancy board and Web #185 Overview department activity are merged to Web main `b8ab797fa57f25e19dd31b8fe093ed2aecce689a`. No inpatient role grant was added; occupancy is not bed readiness, cleaning, reservation or clinical availability.
- **Local integrated acceptance:** Local #81 merged to Local main as `99f58eaffa70ee36cddd461a20ef25f4b550c7ca`. The exact PR-head run [#46930163647](https://github.com/HeapCare/HeapCare.Local/actions/runs/46930163647) and post-merge mainline run [#46931441216](https://github.com/HeapCare/HeapCare.Local/actions/runs/46931441216) both passed. The mainline run used API `873204e3aa6421f9290f2c564ba927fc60a4dd7b`, Web `b8ab797fa57f25e19dd31b8fe093ed2aecce689a` and Observability `2fca0ef67851b4305c34cc6a7c71a87a497969ee`.
- The Local acceptance verified the nine-service Compose stack, persisted synthetic Keycloak identities and tenant/hospital workflows, PostgreSQL logical backup/restore, Chromium Authorization Code + PKCE, authenticated six-role Firefox/WebKit baselines, OPD role guides, IPD requesting-clinician/coordinator request lifecycle, e-prescription composer lifecycle, historical prescription read after explicit patient-identity confirmation, report/screenshot upload and isolated-stack cleanup. Artifact [15634134331](https://github.com/HeapCare/HeapCare.Local/actions/runs/46931441216/artifacts/15634134331) contains run-specific HTML reports, screenshots, traces and PASSED QA notes.
- **Release boundary:** this is synthetic-data technical acceptance, not moderated hospital UAT, clinical/pharmacy policy approval, credential-source SOP approval, manual WCAG 2.2 AA certification, production disaster-recovery testing or go-live approval. Bed-readiness/reservation/housekeeping and discharge policies remain open.
- **IPD admission-desk workflow UX:** Web #187 merged as `2c082d2a8feaa53ede7245dda3de882ee84915e2`. It adds a state-aware review → reasoned decision → inpatient episode confirmation guide and clearly separates bed placement, which remains unavailable in this desk. Read-only users are told that a separate approval permission is required. No role, permission, bed mutation or clinical policy changed. Exact Web CI [#46933396387](https://github.com/HeapCare/HeapCare.Web/actions/runs/46933396387) passed 309 unit tests, TypeScript build, 25 Chromium E2E, real-OIDC suite discovery, Docker/CSP and Firefox/WebKit smoke.
- **Billing workflow UX:** Web #186 merged as `b336d18b9de88dc8778b3de9dba5d71cdcd5c207`. It adds a state-driven OPD billing flow (department/date → eligible visit → invoice → payment/receipt) and fixes the manual billable-visit read guard so the action cannot run without existing `billing.invoice.read`. It adds no permissions, patient identity fields or financial policy. Exact Web run [#46932350990](https://github.com/HeapCare/HeapCare.Web/actions/runs/46932350990) passed 36 test files / 307 tests, 25 Chromium E2E, real-OIDC discovery, Docker/CSP and Firefox/WebKit smoke.
- **Latest billing integration candidate:** Local #82 is open and pins API `873204e3aa6421f9290f2c564ba927fc60a4dd7b` with Web `b336d18b9de88dc8778b3de9dba5d71cdcd5c207`; exact branch run [#46932640304](https://github.com/HeapCare/HeapCare.Local/actions/runs/46932640304) has passed stack startup, Keycloak multi-tenant persistence and PostgreSQL backup/restore but its Chromium PKCE stage is still running. It does not include Web #187 (`2c082d2a8feaa53ede7245dda3de882ee84915e2`); a separate Local integrated acceptance will be needed for that later UI commit. Do not mark billing end-to-end integrated until the exact Local #82 run passes.
- **Governance:** main-branch protection and Render deployment state remain unverified. Do not infer branch protection from missing rulesets; no deployment was initiated.

## Current repository-backed checkpoint — 7 December 2026

This checkpoint records two bounded Billing workspace correctness fixes and their exact Web/Local acceptance. It does not change the full 40-module product scope, release sequencing, finance/privacy approvals or hospital UAT gates.

### Merged Billing implementation and verification

- **Web #292 — Billing catalogue failure and empty states:** merged to Web main as `b9ec25ba4c6804518d8e5ffc9445ee05ce61e67a`. The Service catalogue now distinguishes loading, request failure and a successful response with no active services; failures include a retry action, and invoice issuance remains blocked without an active service. Exact Web CI [#47769141803](https://github.com/HeapCare/HeapCare.Web/actions/runs/47769141803) passed unit/build, Chromium E2E, Firefox/WebKit and Docker/CSP smoke. The focused Billing tests cover retry after a rejected request and an inactive-only catalogue.
- **Local #111 — Billing catalogue real-environment acceptance:** merged as `0bb608ec9c630123644bc23641561596e645decc`. Exact integrated run [#47769165829](https://github.com/HeapCare/HeapCare.Local/actions/runs/47769165829) passed the nine-service Compose/telemetry stack, persisted real-Keycloak identities and tenant workflows, PostgreSQL logical backup/restore, Chromium Authorization Code + PKCE, six-role Firefox/WebKit, OPD and Billing catalogue browser checks, evidence upload and isolated-stack cleanup.
- **Web #293 — Billing daily report context isolation:** merged to Web main as `89294000cb2d5cb77d787b61ac0718311cb34154`. The daily collection report is bound to tenant, hospital and business date; it clears when that context changes, reports its own loading/error state, and ignores stale responses from an earlier request. Exact Web CI [#47771205473](https://github.com/HeapCare/HeapCare.Web/actions/runs/47771205473) passed unit tests, production build, Chromium E2E, Firefox/WebKit and Docker/CSP smoke. Regression tests cover date-change clearing and an older request completing after a newer report.
- **Local #112 — Billing daily report real-environment acceptance:** merged as `bce59b04d2ee19aa1433efb6703486c21af5068e`. Exact integrated run [#47771224554](https://github.com/HeapCare/HeapCare.Local/actions/runs/47771224554) passed the same nine-service real-Keycloak/PKCE and PostgreSQL backup/restore acceptance, the exact Web #293 checkout, six-role browser baseline, OPD journey checks, Billing daily-report context guards, run-specific QA evidence upload and isolated-stack cleanup.
- **Post-merge mainline replay:** Web run [#47772923191](https://github.com/HeapCare/HeapCare.Web/actions/runs/47772923191) and Local run [#47772942011](https://github.com/HeapCare/HeapCare.Local/actions/runs/47772942011) both passed on their merged mainline commits. The Local replay completed the nine-service stack, Keycloak identity/tenant persistence, PostgreSQL backup/restore, Chromium PKCE, six-role Firefox/WebKit, OPD/Billing browser regressions, QA evidence upload and isolated-stack cleanup.

### Release and governance boundary

- These changes improve Billing UI state and reporting-context correctness only. They do not implement patient-wise ledger visibility, patient identity display, deposits/allocation, refunds/credit notes, statutory/GST invoice semantics, reconciliation or accounting controls.
- Patient identity and ledger scope remain gated by Doc #254. Finance/accounting/legal approvals remain required for refunds, tax, numbering, statutory documents and reconciliation. No baseline role grants or new billing permissions were added.
- Exact automated acceptance uses synthetic identities and data. It is not moderated cashier/hospital UAT, finance reconciliation sign-off, statutory approval, manual WCAG 2.2 AA certification or production/go-live approval.

## Current repository-backed checkpoint — 6 December 2026

This checkpoint supersedes the 5 December evidence snapshot below while retaining the same full 40-module product scope, release sequencing and governance gates.

### Merged implementation and verification

- **Web #278 — token-specific My work → Clinical hand-off:** merged as `a3d75c79116c2662ee3f45d64da87668e98975bb`. Exact-head Web CI [#47645813740](https://github.com/HeapCare/HeapCare.Web/actions/runs/47645813740) passed dependency audit, unit tests, production build, Chromium E2E, isolated real-OIDC suite discovery, Docker build/smoke and Firefox/WebKit accessibility smoke. The hand-off carries the opaque queue-entry reference, selected department and hospital-local business date in transient app state; it resolves against the current scoped worklist and highlights the matching token without opening the encounter. Patient identity confirmation and server-side authorization are unchanged; no API, database, permission or baseline-role change. This remains a department-level queue hand-off, not an individually assigned clinician worklist.
- **Web #279 — pending-invoice My work → Billing hand-off:** merged as `31bc7999553fd3b7202d87ba44c770ec9a00b2db`. It carries the selected token number, check-in instant, department and hospital-local business date through transient React state; Billing loads its own authorized queue page and preselects only one exact unique match. An absent/ambiguous match is never guessed and remains available for manual retry. The pending-invoice API contract remains token/status/check-in-time only; no queue-entry ID is added to navigation or storage. Selecting a visit does not issue an invoice or record a payment; existing permission and server-side authorization checks remain unchanged. Exact-head Web CI [#47647422283](https://github.com/HeapCare/HeapCare.Web/actions/runs/47647422283) passed dependency audit, all 496 unit tests, TypeScript/Vite build, Chromium E2E, isolated real-OIDC suite discovery, Docker build/smoke and Firefox/WebKit accessibility smoke.
- **Web #281 — real-OIDC Clinical worklist re-entry:** merged as `da1dd5d2233afab75e0305426dd213c29bdb302a`. The ClinicalUser scenario now follows the My work hand-off, navigates back to Today's work, clears evidence counters, and re-enters Clinical before asserting its entry auto-load. This distinguishes the initial hand-off queue request from a fresh workspace-entry request. Exact-head Web CI [#47652577683](https://github.com/HeapCare/HeapCare.Web/actions/runs/47652577683) and post-merge Web CI [#47652936131](https://github.com/HeapCare/HeapCare.Web/actions/runs/47652936131) passed unit tests, production build, Chromium E2E, real-OIDC suite discovery, Docker smoke and Firefox/WebKit accessibility smoke.
- **Local #105 — Clinical and Billing hand-off real-Keycloak acceptance:** merged as `fe36164f68ee2828dcb34a81667d09c321ea8d65`. Exact PR run [#47652614763](https://github.com/HeapCare/HeapCare.Local/actions/runs/47652614763) passed the nine-service Compose/telemetry stack, persisted real-Keycloak identities and multi-tenant API checks, PostgreSQL logical backup/isolated restore, real-Keycloak Chromium PKCE suite, six-role Firefox/WebKit accessibility baseline, PASSED QA/IPD/Patient Chart evidence, artifact upload and isolated-stack cleanup. The ClinicalUser test proves the exact work token is highlighted without auto-opening the encounter or exposing patient identity; the PatientRegistrar test proves the exact authorized Billing visit is selected without any automatic invoice/payment POST. Push run [#47652610703](https://github.com/HeapCare/HeapCare.Local/actions/runs/47652610703) passed the same integrated acceptance.
- **Web #267** merged as `2561c436336b509d2237c4e2f3b351d2b315e406`. It removes a PlatformOperator accessibility-test timing race by waiting for the authorized Platform navigation group before running the unchanged visible-navigation and keyboard assertions. Exact PR CI [#47591058211](https://github.com/HeapCare/HeapCare.Web/actions/runs/47591058211) and post-merge Web CI [#47591351869](https://github.com/HeapCare/HeapCare.Web/actions/runs/47591351869) passed.
- **Local #101** merged as `b7fefe3ffc5705ba666a4377cff9939bee54da1e`. Its exact integrated acceptance [#47551327666](https://github.com/HeapCare/HeapCare.Local/actions/runs/47551327666) passed nine-service Compose/telemetry, persisted real-Keycloak identities/tenant workflows, PostgreSQL restore, 28 Chromium PKCE tests, six-role Firefox/WebKit baseline, mobile navigation keyboard/name/focus guards, evidence upload and cleanup.
- **Local #103** merged as `9573f02e51c133fbb1c7fbade5800b0ff91dcad3`. Exact-head acceptance [#47591325005](https://github.com/HeapCare/HeapCare.Local/actions/runs/47591325005) passed both CI jobs and the integrated stack, 28 Chromium PKCE tests, six-role Firefox/WebKit baseline and the full OPD browser suite (**13/13 passed**). This includes the cancelled-encounter terminal state before patient identity confirmation, preserved identity gating, no duplicate encounter creation, hospital-local timezone handling, queue terminal-state guidance and responsive checks.
- The PatientRegistrar fixture now creates two adjacent five-minute slots so API-side cancellation consumes the first slot while the browser books the second. The previous HTTP 409 was a synthetic fixture collision; no API cancellation or scheduling semantics changed.
- Local #103 uploaded artifact `heapcare-real-oidc-qa-47591325005` (ID `15963310750`) with HTML reports, screenshots and PASSED QA notes.

- **Web #282 — permission-aware Patient Chart sections:** merged as `66174d3cb9840cd4fcb3b565827f5f5c6cd1d280`. Clinical Workspace now separates Current consultation, Visit history and Prescriptions; history sections remain hidden until explicit identity confirmation and follow existing encounter/identity/prescription permission checks. Section selection resets to Current consultation when identity or access is lost. No API, database, role grant or clinical lifecycle change. Exact Web CI and post-merge Web run [#47655121762](https://github.com/HeapCare/HeapCare.Web/actions/runs/47655121762) passed.
- **Web #283–#285 — Patient Chart real-Keycloak and section-switch browser coverage:** merged as `a17de9703d1fff3d3c43191fa8d69558ef1896cf`, `257bc83bc1bceb2f32f9506621f58b2f4efe4277` and `9744c4b32f0dd221c7b47e7a91430f919d66efde`. Tests use the persisted synthetic ClinicalUser's actual Department A prescription assignment, verify the visible sections after identity confirmation, assert read-only history while Visit history is active, and return to Current consultation before inspecting note fields. Component tests retain the no-prescription-grant visibility case. Web post-merge CI [#47658433357](https://github.com/HeapCare/HeapCare.Web/actions/runs/47658433357) passed.
- **Local #106 — integrated Patient Chart section acceptance:** merged as `8f873f3b80487547010c5386705c3632bf3c846e`. The exact PR-triggered nine-service run [#47658479443](https://github.com/HeapCare/HeapCare.Local/actions/runs/47658479443) passed the real-Keycloak Chromium suite (28/28), authenticated six-role Firefox and WebKit baselines (6/6 each), persisted multi-tenant API checks, PostgreSQL logical backup/restore, evidence upload and isolated secret/volume cleanup. The accepted run checked out exact Web merge `9744c4b32f0dd221c7b47e7a91430f919d66efde`; artifact [15991537732](https://github.com/HeapCare/HeapCare.Local/actions/runs/47658479443/artifacts/15991537732) contains reports and screenshots. This is synthetic-data technical acceptance, not hospital UAT or manual accessibility certification.
- Local post-merge mainline run [#47659269367](https://github.com/HeapCare/HeapCare.Local/actions/runs/47659269367) completed successfully after Local #106 merge commit `8f873f3b80487547010c5386705c3632bf3c846e`. Both `validate` and `Full nine-service Docker stack and API telemetry verification` passed. Evidence includes the nine-service stack, persisted Keycloak identities/tenant workflows, PostgreSQL logical backup/restore of 48 application tables with matching row counts, 28 real-Keycloak Chromium tests, six authenticated Firefox and six WebKit role baselines, the OPD journey regression suite (13/13), Patient Chart prescription-history PASSED QA note, evidence upload and isolated secret/volume cleanup. Artifact [15991812014](https://github.com/HeapCare/HeapCare.Local/actions/runs/47659269367/artifacts/15991812014).

### Current mainline acceptance

- Local post-merge run [#47591902552](https://github.com/HeapCare/HeapCare.Local/actions/runs/47591902552) completed successfully on `main` after Local #103 merge commit `9573f02e51c133fbb1c7fbade5800b0ff91dcad3`. Both `validate` and the full nine-service Docker/API telemetry job passed; this closes the combined mainline verification for Web #267 and Local #101/#103.
- Web post-merge run [#47646045274](https://github.com/HeapCare/HeapCare.Web/actions/runs/47646045274) completed successfully on merge commit `a3d75c79116c2662ee3f45d64da87668e98975bb`.
- Web post-merge run [#47647700224](https://github.com/HeapCare/HeapCare.Web/actions/runs/47647700224) completed successfully for Billing hand-off merge commit `31bc7999553fd3b7202d87ba44c770ec9a00b2db`; all `build-test`, Firefox and WebKit jobs passed.
- Web post-merge run [#47652936131](https://github.com/HeapCare/HeapCare.Web/actions/runs/47652936131) completed successfully for Web #281 commit `da1dd5d2233afab75e0305426dd213c29bdb302a`; build/test, Chromium E2E, Docker smoke and Firefox/WebKit jobs passed.
- Local post-merge run [#47653302355](https://github.com/HeapCare/HeapCare.Local/actions/runs/47653302355) completed successfully after Local #105 merge commit `fe36164f68ee2828dcb34a81667d09c321ea8d65`. Both `validate` and `Full nine-service Docker stack and API telemetry verification` jobs passed on `main`, including the real-Keycloak Chromium journey, six-role Firefox/WebKit baseline, multi-tenant API checks, PostgreSQL backup/restore, PASSED QA evidence upload and isolated-stack secret/volume cleanup. This confirms the Clinical and Billing hand-off integration on Local mainline.
- Local #101's earlier post-merge retry [#47590400153](https://github.com/HeapCare/HeapCare.Local/actions/runs/47590400153) completed infrastructure/restore and Chromium PKCE, but was cancelled during the Firefox/WebKit stage by the subsequent Local #103 main push. It is not a passing post-merge baseline.
- The Local #103 exact-head and post-merge mainline checks are both accepted; the previous pending-mainline note is superseded by the successful run above.

### Remaining product and release gates

- The master register remains 13 Partial, 25 Planned and 2 Deferred / optional; its 108 atomic rows are an inventory count, not a percentage-complete calculation.
- Moderated hospital usability sessions and manual OS/native screen-reader/keyboard/mobile/zoom review for WCAG 2.2 AA remain outstanding. Automated CI is not a conformance certificate.
- IPD role/scope activation, admission-before-bed sequencing, bed readiness/reservation/override, cancellation/discharge and production clinical activation still require hospital approval; no baseline IPD grants were added.
- Diagnosis terminology/governance (Doc #284 / ADR-022), diagnostic orders/results, full longitudinal Patient Chart and follow-up remain incomplete or approval-gated.
- Pharmacy acknowledgement/dispensing, inventory/returns and nursing MAR remain separate workflows.
- Billing patient identity and patient-wise ledger access remain blocked on Doc #254.
- Main-branch protection remains unverified via the connected GitHub capability; repository administrator verification is required. Production identity/hosting/domain/DR planning remains deferred under Doc #197.

## Historical repository-backed checkpoint — 5 December 2026

This checkpoint adds implementation and acceptance evidence after the 2 December roadmap baseline. It does not change the 40-module scope, release sequence, module maturity counts or hospital-governance gates.

### Merged technical increments

- **Read-only IPD bed board:** Web [#258](https://github.com/HeapCare/HeapCare.Web/pull/258) merged as `94ee63fa935702b171dfcdd7dc81bd7ace54c67e`, adding paging, page-preserving refresh and recoverable read-error regression coverage. Web [#260](https://github.com/HeapCare/HeapCare.Web/pull/260) merged as `1f8cd91fda1d0834ed86564f5325a66008560c43`, resetting board pagination to page 1 when API base URL, tenant or Hospital scope changes. Exact-head and post-merge Web CI passed for #260.
- **Real-Keycloak IPD denial:** Local [#97](https://github.com/HeapCare/HeapCare.Local/pull/97) merged as `c4f00b448e198017fe1173d1c355f9b310b02584`. It asserts HTTP 403 from `GET /api/v1/hospitals/{hospitalId}/ipd/beds` for all five baseline tenant roles and PlatformOperator, plus absence of all six ADT/bed permissions in the five persisted baseline tenant contexts.
- **IPD API contract docs:** API [#213](https://github.com/HeapCare/HeapCare.Api/pull/213) merged as `a0a88b719e1d2f48acd507469e77a198036f7a96`. The contract now documents bed-board paging, stable ordering, response minimization, same-assignment tenant/hospital/department visibility, fail-closed context behavior and the fact that an unoccupied bed is not necessarily ready, clean or reserved.
- **Role navigation target sizing:** Web [#261](https://github.com/HeapCare/HeapCare.Web/pull/261) merged as `0bce25867d510a7f88b0749b5f821cd4843667ef`, giving task-navigation disclosure controls a 40px minimum height and 11px labels. Web [#262](https://github.com/HeapCare/HeapCare.Web/pull/262) merged as `f4f1d9946c0602b0aa6068794140519605585d85`, applying a 40px minimum height to destination links, including the narrow-screen layout. Exact PR and post-merge Web CI passed.
- **Local cross-repository navigation acceptance:** Local [#99](https://github.com/HeapCare/HeapCare.Local/pull/99) and [#100](https://github.com/HeapCare/HeapCare.Local/pull/100) merged as `c1c9bc709d17dabd18431f62f6af5d74b332c8fc` and `1b18791802e6d2113390e37a33936c2b84a9ad7a`. These add selected-Web source guards so the Local real-Keycloak browser workflow verifies both desktop disclosure controls and 390px mobile destination-link targets.
- **Patient Chart history:** Local mainline acceptance reverified the real-Keycloak signed/cancelled prescription-history journey after patient-identity confirmation. It excludes drafts and does not describe pending pharmacy hand-off as acknowledgement or dispensing.

### Exact mainline acceptance evidence

- Local exact-head PR run [#47537513984](https://github.com/HeapCare/HeapCare.Local/actions/runs/47537513984) and post-merge Local mainline run [#47538184730](https://github.com/HeapCare/HeapCare.Local/actions/runs/47538184730) passed their two jobs.
- Post-merge Local #47538184730 passed the nine-service Compose/API telemetry stack, persisted real-Keycloak identity/tenant checks, IPD baseline denial checks, PostgreSQL logical backup/restore of 48 application tables with matching row counts, 28 Chromium PKCE browser tests, six Firefox and six WebKit authenticated role-baseline tests, Patient Chart prescription-history journey, evidence upload and isolated-stack cleanup.
- Artifact `heapcare-real-oidc-qa-47538184730` (ID `15939753918`) contains run-specific HTML reports, screenshots, traces and PASSED QA notes.
- Web #260 exact-head run [#47538148783](https://github.com/HeapCare/HeapCare.Web/actions/runs/47538148783) and post-merge run [#47538490226](https://github.com/HeapCare/HeapCare.Web/actions/runs/47538490226) passed build/test, browser E2E, Docker smoke and Firefox/WebKit browser smoke.
- Web #262 exact-head run [#47547163499](https://github.com/HeapCare/HeapCare.Web/actions/runs/47547163499) and post-merge Web mainline run [#47547553066](https://github.com/HeapCare/HeapCare.Web/actions/runs/47547553066) passed build/test, mobile viewport browser E2E, Docker smoke and Firefox/WebKit browser smoke.
- Post-merge Local mainline run [#47548297766](https://github.com/HeapCare/HeapCare.Local/actions/runs/47548297766), on Local `1b18791802e6d2113390e37a33936c2b84a9ad7a`, checked out exact Web #262 SHA `f4f1d9946c0602b0aa6068794140519605585d85`. It passed the selected-Web mobile target source guard, nine-service Compose/API telemetry, persisted Keycloak identities and tenant memberships, PostgreSQL logical backup/restore, 28 Chromium PKCE tests, six persisted-role baselines on Firefox and six on WebKit including 390px mobile destination-link assertions, the combined 12/12 OPD journey browser suite, PASSED terminal-state note generation, artifact upload and cleanup. Artifact `heapcare-real-oidc-qa-47548297766` (ID `15945040755`).

### Evidence limits and remaining gates

- Earlier Local #47538184730 skipped its independent timezone, Queue-copy and OPD terminal-state regression steps and the branch-only Patient Chart source-contract guard; the Patient Chart browser journey and PASSED note did run. Newer Local #47548297766 executes the always-on Patient Chart/OPD source-contract checks and combined 12-test OPD journey suite, including the timezone scenario. Separate targeted timezone/Queue feature-branch steps remain intentionally branch-gated. The six-role Firefox/WebKit baseline intentionally skips the separate custom-role mutation test.
- The 40-module register remains 13 Partial, 25 Planned and 2 Deferred / optional, with 103 atomic feature rows currently recorded. These are inventory counts, not percentage complete; the register still needs deeper residual workflow decomposition across the full catalogue.
- Moderated first-time-user hospital sessions, manual native screen-reader/OS testing and qualified WCAG 2.2 AA review remain open. Automated browser smoke is not conformance evidence.
- IPD role/scope activation, admission-before-bed sequencing, bed readiness/reservation/override, cancellation/discharge policy and any production clinical activation remain subject to hospital approval. No baseline IPD permission was granted.
- The Patient Chart remains a partial longitudinal record. Structured diagnosis governance, diagnostic orders/results, follow-up, broader clinical lifecycle and credential-verification SOP remain incomplete or approval-gated.
- Pharmacy acknowledgement/dispensing, inventory/returns and nursing MAR remain separate features requiring their own workflow, integration, access and clinical/pharmacy acceptance.
- Billing patient-identity/ledger visibility decisions remain open under Doc #254. Do not expand billing patient identity or ledger access based on this technical checkpoint.
- Main-branch protection status remains unverified through the connected integration; repository administrator verification is still required. Production identity, hosting, domain and DR planning remain deferred under Doc #197.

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


## 6 December 2026 — Appointment reschedule lookup race hardening

- Web PR [#286](https://github.com/HeapCare/HeapCare.Web/pull/286) merged as `8cfc8026fe14ca794ef7d1678e99d059f0d356f2`.
- Reschedule provider-session and slot lookups now use independent latest-request-wins guards. Earlier requests cannot replace newer date/session results; pending reads are invalidated when the reschedule is closed, appointment context changes, or the component unmounts. The UI clears old choices immediately and explains provider-session/slot loading and empty results.
- Deferred-promise regression tests cover both date and provider-session response ordering. Exact-head Web PR CI [#47662402522](https://github.com/HeapCare/HeapCare.Web/actions/runs/47662402522) and post-merge mainline [#47662770772](https://github.com/HeapCare/HeapCare.Web/actions/runs/47662770772) passed the full unit/build/Chromium/OIDC-discovery/Docker smoke/Firefox/WebKit pipeline.
- No API, database, permission, role, cancellation or booking lifecycle changes. Appointment & Scheduling remains **Partial**: waitlist, reminders, no-show handling, broader booking concurrency/idempotency and manual receptionist usability remain open.


## 6 December 2026 — Reschedule timezone, capability-accurate guidance and pharmacy decomposition

- **Web #287 — provider-timezone reschedule slots:** merged as `935262cd6973808f3ef704d839e586a10c247e72`. Reschedule slot labels and accessible button names now use the selected provider session's IANA timezone, while the original UTC slot value remains unchanged in the reschedule request. Exact-head Web CI [#47663964676](https://github.com/HeapCare/HeapCare.Web/actions/runs/47663964676) passed build/test, browser E2E, real-OIDC suite discovery, Docker smoke and Firefox/WebKit accessibility jobs. Post-merge Web mainline [#47677802571](https://github.com/HeapCare/HeapCare.Web/actions/runs/47677802571) passed. No API, database, booking, role, permission or clinical workflow behavior changed.
- **Web #288 — Overview guidance follows effective permissions:** merged as `55fb18721a8175a764361eb835b8350dc6ba9e2f`, under UX epic [Doc #274](https://github.com/HeapCare/HeapCare.Doc/issues/274). When effective capability flags are available, built-in role labels no longer cause the Overview to describe tasks that the selected membership cannot access. Guidance now reflects one available work area, multiple capability-backed work areas and the no-shortcut case; multi-area guidance points to the displayed recommended first step. Exact-head Web CI [#47678022681](https://github.com/HeapCare/HeapCare.Web/actions/runs/47678022681) passed all three jobs, including unit/build/Chromium/Docker and Firefox/WebKit. Post-merge Web mainline [#47678408947](https://github.com/HeapCare/HeapCare.Web/actions/runs/47678408947) was still in progress at this checkpoint; do not count post-merge CI as passed until it completes. This is explanatory UI only; API authorization and permissions are unchanged.
- **Doc #311 — pharmacy feature decomposition:** merged as `02d32818cb33d6f8e70ccd29266472ea9da3e385`. The feature register now separates M14 into four planned features: prescription hand-off acknowledgement/rejection (HC-M14-001), full/partial dispensing and controlled substitution (HC-M14-002), pharmacy stock lots/batch/expiry/FEFO and reconciliation (HC-M14-003), and returns/reversals/wastage/recalls (HC-M14-004). Pharmacy dispensing remains distinct from nursing MAR (M09), while vendor/PO ownership remains in Procurement (M20). All four are still Planned and require hospital pharmacy/clinical role, formulary and workflow approval before runtime implementation or activation.
- The feature register now contains **108 atomic rows** across the 40 catalogue modules. The maturity labels remain **13 Partial, 25 Planned and 2 Deferred / optional**. Neither row counts nor module labels are completion percentages. The master register remains an expanding decomposition; residual workflows, actor/permission matrices, data scopes, audit requirements, acceptance tests and manual evidence still need to be captured for all modules.
- **Current PR queue:** no open pull requests were returned by the connected HeapCare organization search after these merges. This is not a declaration that the product or any module is complete.


## 6 December 2026 — OPD appointment, patient-tab and department-queue continuity

- **Web #289 — Appointment Booking queue guidance:** merged as `fbad974a9eb2d110a33c70b8586af8284fb5b0db`. Appointment Booking now describes queue information as the **last recorded** status rather than live, reuses the shared Waiting/Completed/Cancelled/No-show guidance, and shows a Queue hand-off only when the effective membership has queue-read/manage access. Exact-head Web CI [#47680214767](https://github.com/HeapCare/HeapCare.Web/actions/runs/47680214767) passed. Local [#107](https://github.com/HeapCare/HeapCare.Local/pull/107) merged as `370baff727ec01f3c33915c6a160046276e91c7a`; exact integrated run [#47680223034](https://github.com/HeapCare/HeapCare.Local/actions/runs/47680223034) and post-merge Local mainline [#47680984438](https://github.com/HeapCare/HeapCare.Local/actions/runs/47680984438) passed.
- **Web #290 — isolate patient-specific drafts:** merged as `789d988b3c33c0d24ee39caa889c3f1673d875c4`. Switching to a different patient clears the unsaved appointment visit reason and queue cancellation/no-show reason; activating the already-current patient tab preserves that patient's draft. The browser regression selects an appointment slot for each synthetic patient and verifies the new patient's draft starts blank. Exact-head Web CI [#47681881691](https://github.com/HeapCare/HeapCare.Web/actions/runs/47681881691) and post-merge Web mainline [#47682262554](https://github.com/HeapCare/HeapCare.Web/actions/runs/47682262554) passed. Local [#109](https://github.com/HeapCare/HeapCare.Local/pull/109) merged as `71bef13e6c7f58e272cde0fff750bdaff58b27f9`; exact integrated run [#47681897510](https://github.com/HeapCare/HeapCare.Local/actions/runs/47681897510) and post-merge Local mainline [#47682691325](https://github.com/HeapCare/HeapCare.Local/actions/runs/47682691325) passed.
- **Web #291 — preserve department queue results across patient tabs:** merged as `ef05b440adfe53a4596b54a976da683dc384cfc5`. The patient-context reset now preserves the existing department/date queue result set when the selected patient changes while Queue remains open, but clears the unsaved queue-action reason and patient-bound appointment/visit context. Tenant/hospital/department changes still clear the queue result set. Exact-head Web CI [#47682394957](https://github.com/HeapCare/HeapCare.Web/actions/runs/47682394957) and post-merge Web mainline [#47682735610](https://github.com/HeapCare/HeapCare.Web/actions/runs/47682735610) passed. Local [#110](https://github.com/HeapCare/HeapCare.Local/pull/110) merged as `9fda3e4d6a8b60d9e7951aa6173a244d8721fe3f`; exact integrated run [#47682825689](https://github.com/HeapCare/HeapCare.Local/actions/runs/47682825689) and post-merge Local mainline [#47683548409](https://github.com/HeapCare/HeapCare.Local/actions/runs/47683548409) passed.
- All three Web/Local pairs passed their relevant unit/build, browser, Docker/CSP or nine-service integration, real-Keycloak/PKCE, six-role Firefox/WebKit, PostgreSQL restore, report generation, artifact upload and cleanup stages as applicable. No API, database schema, permission grant, role definition, queue transition or clinical lifecycle semantics changed.
- The feature register remains **108 atomic rows** across 40 modules, with **13 Partial, 25 Planned and 2 Deferred / optional** maturity labels. These UX reliability fixes refine existing M40 OPD/queue behavior; they do not mark Reception, Appointments, Queue or any whole module complete and do not change product completion percentages.
- **Still open:** moderated receptionist/clinician/admission/billing usability sessions; native OS/screen-reader/keyboard/contrast/zoom/reflow testing and qualified WCAG 2.2 AA review; broader longitudinal Patient Chart, diagnosis/diagnostics/follow-up and approved clinician assignment model; pharmacy/MAR work; and billing identity/ledger decisions. Automated CI is not hospital UAT or manual accessibility certification.
- **Repository administration limitation:** branch-protection read requests for Web, API, Local and Doc returned HTTP 403 (“Resource not accessible by integration”). Main-branch protection is therefore **not verified** through this connection and must be confirmed by a repository administrator; do not interpret merged PRs or green CI as proof that branch protection is enabled.
- The connected HeapCare PR search returned no open PRs after the code merges at this checkpoint; the documentation reconciliation is being recorded separately. This does not mean the product is complete.
## 9 December 2026 — clinical worklist timezone and Patient Chart history accessibility

- **Hospital-timezone worklist date:** Web [#301](https://github.com/HeapCare/HeapCare.Web/pull/301) merged as `9203250293dd9bc3b0c451419c6e69d1e187cd89`. The Clinical worklist now uses the shared hospital-business-date helper when no preferred business date is supplied; a deterministic regression covers 19:00 UTC rolling into the next calendar day in `Asia/Kolkata`. Exact Web CI [#48275263931](https://github.com/HeapCare/HeapCare.Web/actions/runs/48275263931) and post-merge Web mainline [#48277519885](https://github.com/HeapCare/HeapCare.Web/actions/runs/48277519885) passed. Local [#120](https://github.com/HeapCare/HeapCare.Local/pull/120) merged as `3d454920dee45ceca6c7426d13c193fa67178b0e`; exact real-Keycloak/PostgreSQL acceptance [#48275353536](https://github.com/HeapCare/HeapCare.Local/actions/runs/48275353536) passed. Post-merge Local mainline [#48277532770](https://github.com/HeapCare/HeapCare.Local/actions/runs/48277532770) completed successfully across the 69-step full-stack job and 13-step validation job. QA evidence artifact [#16271595145](https://github.com/HeapCare/HeapCare.Local/actions/runs/48277532770/artifacts/16271595145) contains the real-OIDC browser reports and notes.
- **Patient Chart history pagination accessibility (in validation):** Web [#302](https://github.com/HeapCare/HeapCare.Web/pull/302) adds polite announcements for loaded visit/prescription history counts and marks each region busy while a page is fetched. Exact Web CI [#48278032419](https://github.com/HeapCare/HeapCare.Web/actions/runs/48278032419) passed all jobs. Paired Local [#121](https://github.com/HeapCare/HeapCare.Local/pull/121) pins the exact Web head and adds a selected-source guard; its nine-service real-Keycloak/PostgreSQL acceptance [#48278173553](https://github.com/HeapCare/HeapCare.Local/actions/runs/48278173553) was still running at this checkpoint. Neither PR is merged; do not count the slice as accepted yet.
- Both changes are presentation/context and accessibility refinements only. They do not change API contracts, database records, patient identity, tenant/hospital/department scope, queue lifecycle, prescription lifecycle, clinical permissions, role grants or clinical authority.
- The feature-register baseline remains 108 atomic rows across 40 catalogue modules, with 13 Partial, 25 Planned and 2 Deferred / optional maturity labels. These refinements do not complete a catalogue module.
- Moderated hospital-user walkthroughs, qualified manual accessibility/WCAG 2.2 AA review and other clinical/operational release gates remain outstanding. Automated CI is technical regression evidence, not hospital UAT or accessibility certification.
## 9 December 2026 follow-up — Patient Chart pagination accessibility merged

- Web [#302](https://github.com/HeapCare/HeapCare.Web/pull/302) merged as `d9d158c6cacdc58293d37f048901f94bd1b893b1`; exact-head Web CI [#48278032419](https://github.com/HeapCare/HeapCare.Web/actions/runs/48278032419) passed build/tests, Chromium E2E, Docker smoke and Firefox/WebKit accessibility jobs.
- Local [#121](https://github.com/HeapCare/HeapCare.Local/pull/121) merged as `4c359da6e7397354f671ba5e3023e54bbbc848b6`; exact integrated run [#48278173553](https://github.com/HeapCare/HeapCare.Local/actions/runs/48278173553) passed 70 steps in the nine-service real-Keycloak/PostgreSQL job and all 13 Local validation steps. QA evidence artifact [#16271486512](https://github.com/HeapCare/HeapCare.Local/actions/runs/48278173553/artifacts/16271486512).
- The history views now announce the loaded visit/prescription counts through polite live regions and expose `aria-busy` while a page is loading. Read-only history, API paging, hospital/department scoping, identity confirmation, permissions and prescription lifecycle are unchanged.
- Post-merge Web mainline [#48279365844](https://github.com/HeapCare/HeapCare.Web/actions/runs/48279365844) and Local mainline [#48279377961](https://github.com/HeapCare/HeapCare.Local/actions/runs/48279377961) both completed successfully. Web passed build/test, Chromium E2E, Docker smoke/cleanup and Firefox/WebKit accessibility; Local passed the 70-step nine-service real-Keycloak/PostgreSQL integration and 13-step validation. Local QA evidence artifact [#16272235390](https://github.com/HeapCare/HeapCare.Local/actions/runs/48279377961/artifacts/16272235390).
- This is not manual accessibility certification or moderated hospital UAT. Native screen-reader/keyboard/mobile testing, WCAG 2.2 AA review and first-time-user validation remain open. Feature maturity labels and the 108-row register are unchanged.
## 9 December 2026 — personal appointments preview clarity and Clinical journey busy state

- **Personal appointment preview clarity:** Web [#303](https://github.com/HeapCare/HeapCare.Web/pull/303) merged as `43a1edad97c8f64fbaf8db5d910c2147551d0561`. The preview now explains that it lists only appointments linked to the signed-in staff profile under an effective hospital/department assignment and is distinct from the broader department worklist. It announces the loaded count politely and exposes `aria-busy` while loading. Exact Web CI [#48281444351](https://github.com/HeapCare/HeapCare.Web/actions/runs/48281444351) passed build/test, Chromium E2E, Docker smoke and Firefox/WebKit. Local [#122](https://github.com/HeapCare/HeapCare.Local/pull/122) merged as `e2d2ff620868b4fb5ac6b6296371eb5b8595b9f9`; exact integration [#48281475547](https://github.com/HeapCare/HeapCare.Local/actions/runs/48281475547) passed 71 nine-service real-Keycloak/PostgreSQL steps and 13 validation steps. Post-merge Web mainline [#48291015182](https://github.com/HeapCare/HeapCare.Web/actions/runs/48291015182) passed all jobs; Local mainline [#48291028315](https://github.com/HeapCare/HeapCare.Local/actions/runs/48291028315) passed 71 integration steps and 13 validation steps. QA evidence artifact [#16278896268](https://github.com/HeapCare/HeapCare.Local/actions/runs/48291028315/artifacts/16278896268).
- **Clinical journey worklist busy state (in validation):** Web [#304](https://github.com/HeapCare/HeapCare.Web/pull/304) adds region-level `aria-busy={queueLoading}` to the consultation journey panel and tests both loading and ready states. Exact Web CI [#48291235998](https://github.com/HeapCare/HeapCare.Web/actions/runs/48291235998) passed all 15 build/test steps, 9 Firefox steps and 9 WebKit steps. Paired Local [#123](https://github.com/HeapCare/HeapCare.Local/pull/123) pins the exact Web head and verifies the annotation plus tests in a full real-Keycloak/PostgreSQL stack. Its guard was corrected to match the actual regression test name; corrected Local head `fd5c81eb0a15e2de2d7da811d91c48eea793e7d3` is running exact integration [#48291736266](https://github.com/HeapCare/HeapCare.Local/actions/runs/48291736266), with validation 13/13 passed and the nine-service job still in progress (37/70 at this checkpoint).
- Both slices are accessibility/explanatory changes only. Appointment staff-profile filtering, effective-assignment checks, patient-identity privacy, department worklist semantics, queue state, API contracts, clinical permissions, role grants and clinical authority are unchanged.
- The feature-register baseline remains 108 atomic rows across the 40 catalogue modules: 13 Partial, 25 Planned and 2 Deferred / optional. Neither slice completes a catalogue module.
- Moderated hospital-user testing and qualified manual keyboard/screen-reader/mobile/WCAG 2.2 AA review remain separate acceptance gates. Automated browser CI is not hospital UAT or accessibility certification.
## 9 December 2026 — Clinical worklist journey busy state merged

- Web [#304](https://github.com/HeapCare/HeapCare.Web/pull/304) merged as `cbf227aaa0d6f01fd93d0770c95e1be7ea181b3e`. The Clinical consultation journey region now exposes `aria-busy` while the existing department worklist request is loading. Tests cover both loading and ready state. Exact Web CI [#48291235998](https://github.com/HeapCare/HeapCare.Web/actions/runs/48291235998) passed build/test 15/15, Firefox 9/9 and WebKit 9/9. Web post-merge mainline [#48292860067](https://github.com/HeapCare/HeapCare.Web/actions/runs/48292860067) passed all jobs: build/test 15/15, Firefox 9/9 and WebKit 9/9.
- Local [#123](https://github.com/HeapCare/HeapCare.Local/pull/123) merged as `977dec7b0071a9f024853a81f5f6eb945d206c8d`. Exact real-Keycloak/PostgreSQL integration [#48291736266](https://github.com/HeapCare/HeapCare.Local/actions/runs/48291736266) passed 72 full-stack steps and 13 validation steps; QA artifact [#16278551522](https://github.com/HeapCare/HeapCare.Local/actions/runs/48291736266/artifacts/16278551522). Local post-merge mainline [#48292870594](https://github.com/HeapCare/HeapCare.Local/actions/runs/48292870594) passed validation 13/13 and remained in the nine-service job at Compose startup (37/70) at this documentation checkpoint; do not label Local mainline replay as passed until it completes.
- This is an accessibility annotation only. It does not change queue queries, queue rows, patient identity, encounter state, API behavior, hospital/department scope, role permissions, clinical privileges or clinical authority.
- Feature maturity remains unchanged: 108 atomic rows across 40 catalogue modules, 13 Partial, 25 Planned and 2 Deferred / optional. This does not mark the OPD or Clinical module complete.
- Manual native assistive-technology review, qualified WCAG 2.2 AA assessment and moderated hospital usability remain separate release gates. Automated CI does not substitute for them.
## 9 December 2026 follow-up — Clinical journey busy-state mainline verified

- Post-merge Local mainline [#48292870594](https://github.com/HeapCare/HeapCare.Local/actions/runs/48292870594) completed successfully: 72/72 steps in the nine-service real-Keycloak/PostgreSQL job and 13/13 validation steps. QA evidence artifact [#16277043957](https://github.com/HeapCare/HeapCare.Local/actions/runs/48292870594/artifacts/16277043957). Web post-merge mainline [#48292860067](https://github.com/HeapCare/HeapCare.Web/actions/runs/48292860067) also passed build/test, Chromium E2E, Docker smoke and Firefox/WebKit.
- Therefore Web #304 / Local #123 are now fully mainline-verified, not merely exact-PR verified.
- New follow-up **actual department worklist region busy state** is in validation: Web [#305](https://github.com/HeapCare/HeapCare.Web/pull/305) adds a named `Department worklist` region with `aria-busy` bound to the current queue-loading flag and a deferred-request test. Exact Web run [#48294012036](https://github.com/HeapCare/HeapCare.Web/actions/runs/48294012036) has passed Firefox 9/9 and WebKit 9/9; build/test is in Chromium E2E. Paired Local [#124](https://github.com/HeapCare/HeapCare.Local/pull/124) pins the exact Web commit; its real-Keycloak/PostgreSQL job is at 36/71 and validation at 7/12 at this checkpoint, with no failures reported.
- The change remains accessibility-only; request parameters, queue data, patient identity, encounter/queue actions, scope, roles, permissions and clinical authority are unchanged. Feature maturity labels remain 108 rows / 13 Partial / 25 Planned / 2 Deferred or optional. Manual WCAG 2.2 AA and moderated hospital usability remain outstanding.


## Latest verified delivery checkpoint — 12 December 2026

This checkpoint supersedes the earlier 6–9 December operational status where newer verified evidence is available. It does not change the 40-module scope or maturity counts.

### Merged and verified slices

- **Appointment session reliability:** Web #312 merged as `011080fa148fc203227dd153d4834b07ac45617b`; Local #131 merged as `d5deba5c9173fb998050f8f99b1d51b03bbffc9b`. Exact Local acceptance [#48938274946](https://github.com/HeapCare/HeapCare.Local/actions/runs/48938274946) passed validation 13/13 and the full nine-service real-Keycloak/PostgreSQL workflow. Web post-merge mainline [#48938568587](https://github.com/HeapCare/HeapCare.Web/actions/runs/48938568587) passed all three jobs. Local post-merge mainline [#48939027416](https://github.com/HeapCare/HeapCare.Local/actions/runs/48939027416) also completed successfully: nine-service stack, real-Keycloak PKCE, six-role Firefox/WebKit baseline, PostgreSQL backup/restore, evidence upload and cleanup all passed.
- **Read-only IPD bed-board announcements:** Web #313 merged as `0284c793d641ceddb5b28f67b3138399163c666d`; Local #133 merged as `4e1551f9a67ce85a4c40bde25dd242cb3d14ca68`. Web exact-head CI [#48938851894](https://github.com/HeapCare/HeapCare.Web/actions/runs/48938851894) passed build/test, Chromium E2E, Firefox and WebKit jobs. Local exact-source acceptance [#48939252712](https://github.com/HeapCare/HeapCare.Local/actions/runs/48939252712) passed both validation and the full nine-service workflow, including the read-only bed-board source guard, PostgreSQL backup/restore, real-Keycloak PKCE, authenticated six-role Firefox/WebKit baseline, evidence upload and cleanup.
- **Post-merge mainline verification:** Web mainline [#48939913544](https://github.com/HeapCare/HeapCare.Web/actions/runs/48939913544) completed successfully: build/test 15/15, Firefox accessibility smoke 9/9 and WebKit accessibility smoke 9/9. Local mainline [#48939919266](https://github.com/HeapCare/HeapCare.Local/actions/runs/48939919266) has passed validation 13/13 and is still running the full nine-service replay (Playwright dependency/browser preparation is active at the latest check; 27 success steps, no failures). Do not mark Local mainline as passed until the full workflow conclusion is successful.

### Scope and release boundaries

- Appointment changes guard stale provider-slot responses and preserve keyboard focus while switching provider sessions. No appointment API, database, booking lifecycle, patient identity, role, permission or authorization behavior changed.
- Bed-board changes only expose loading state on the existing authorized read-only occupancy region and politely announce the count. No patient/admission identity is displayed. An unoccupied bed is not necessarily cleaned, reserved, available or clinically ready.
- No IPD read/admit/assign/transfer/cancel/discharge permission has been granted. Bed readiness, cleaning, reservation, placement, transfer, cancellation, discharge and billing hand-off policies remain hospital-approval gated.
- TenantAdmin delegation, clinician diagnosis/e-prescription lifecycle, patient identity and patient-wise billing visibility, facility-site scope inheritance and cross-hospital patient sharing remain subject to their explicit decision/approval issues. No runtime behavior is to be inferred from draft proposals.
- Manual native keyboard/screen-reader/OS testing and moderated hospital-user acceptance remain not run. Automated browser and real-Keycloak tests are regression evidence, not WCAG 2.2 AA conformance or hospital UAT.

### Next execution gate

Continue only policy-neutral UX, reliability and test work on already-approved behavior. Before starting approval-gated identity, clinical, billing-visibility or IPD mutations, obtain and record the corresponding product/security/hospital decision. Review the post-merge Web and Local mainline runs above before opening another implementation slice.
