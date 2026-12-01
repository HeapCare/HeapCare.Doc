# HeapCare Master Feature Register

**Baseline:** 2026-12-01  
**Authority:** [Enterprise Master Product Roadmap](enterprise-master-roadmap.md)  
**Master tracker:** [HeapCare.Doc #268](https://github.com/HeapCare/HeapCare.Doc/issues/268)

## Evidence-based progress snapshot — 1 December 2026

The 40-module register currently reports **13 Partial, 25 Planned, and 2 Deferred / optional**. No broad module group is marked `Implemented — verified`. These counts are module maturity labels, not feature completion percentages.

The register contains **9 atomic feature rows so far**. This is only the first decomposition of the OPD/doctor/IPD/pharmacy core; the remaining requirements across all 40 modules still need atomic feature IDs, acceptance criteria and evidence. Do not infer that the 9 rows represent all planned work or calculate a product-wide completion percentage from them.

Latest vertical-slice checkpoints:
- **OPD e-prescription foundation:** API #188, Web #157 and Local #70 are merged. Local run [#46637756996](https://github.com/HeapCare/HeapCare.Local/actions/runs/46637756996) passed the nine-service real-Keycloak workflow, PostgreSQL logical backup/restore, 16 Chromium tests and 6 tests each on Firefox and WebKit. This proves the implemented draft/sign/cancel/reissue and pending pharmacy-outbox foundation only—not pharmacy acknowledgement, dispensing, stock/MAR or clinical/pharmacy sign-off.
- **OPD-linked IPD admission request:** API #193 is a clean, current-main-based candidate. Exact-head API CI, PostgreSQL migration rehearsal and Docker integration passed; migration generation passed 36 unit and 313 integration tests. Local #71 run [#46643640874](https://github.com/HeapCare/HeapCare.Local/actions/runs/46643640874) passed the API-level real-Keycloak request/approval flow against API #193 commit `0b6008856490d1a5e0320f5cc2aed8f749126e08` and Web #158 commit `9193eab2ba4d7773ad785e563de86dba317b7bd3`; it did not contain the later Web #159 UI scenario. Local #71 now has head `d27e19930494e3e86c698a381fb7b5ec87f66499` and pins Web #159 head `d35fc3cc4669ffc0d40446422ce05f02c4722170`. The initial combined UI run [#46654767236](https://github.com/HeapCare/HeapCare.Local/actions/runs/46654767236) failed because the test skipped patient-identity confirmation; that interaction is now explicit. The next run [#46657705438](https://github.com/HeapCare/HeapCare.Local/actions/runs/46657705438) passed doctor request submission but failed because the coordinator response listener was attached after the hidden admissions component had fetched its list. Its snapshot confirmed the pending request was loaded and patient identity withheld. The listener now starts before sign-in/context selection. Updated Local run [#46659233853](https://github.com/HeapCare/HeapCare.Local/actions/runs/46659233853) is in progress; combined Web UI acceptance remains pending.
- **Release boundary:** IPD request/approval permissions remain absent from the five baseline system roles. The admission-request UI candidate exists, but its exact-ref real-Keycloak integration has not yet passed; the hospital-approved role matrix, nursing/MAR, bed reservation/readiness, discharge and hospital UAT remain incomplete.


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
| HC-M05 | OPD Management | 1 | Yes | Partial | Check-in, queue, encounter, API e-prescription lifecycle and encounter-bound Web composer foundations exist; integrated API/Web/Local prescription acceptance passed. Verified doctor onboarding UX, diagnosis catalogue, broader chart context and complete OPD remain |
| HC-M06 | IPD Management | 2 | Yes | Partial | Admission/list/detail/bed assignment/transfer foundation exists. OPD-linked request/approval is implemented on clean current-main API candidate PR #193; exact-head API CI, PostgreSQL migration rehearsal, Docker integration and Local #71 real-Keycloak/browser acceptance all pass. Admission desk UI, bed lifecycle, nursing/doctor UI, discharge and approved role matrix remain |
| HC-M07 | Emergency & Trauma Management | 2 | Hospital-dependent | Planned | Emergency registration, triage, trauma, MLC, urgent orders and transfer workflow |
| HC-M08 | EMR/EHR | 1–2 | Yes | Partial | Patient Chart summary/prior OPD history exists; longitudinal record, problem/allergy/medication lists, terminology, documents and governed signatures remain |
| HC-M09 | Nursing Management | 2 | Yes for IPD pilot | Planned | Assessments, care plans, observations, handover, tasks, MAR and escalation |
| HC-M10 | Operation Theatre Management | 2 | Hospital-dependent | Planned | OT scheduling, pre-op/consent, safety checklist, anaesthesia, operation notes and recovery |
| HC-M11 | ICU/CCU/HDU Management | 2 | Hospital-dependent | Planned | Critical-care bed, observations, infusion/ventilator documentation and escalation |
| HC-M12 | Laboratory Information System | 3 | Basic diagnostics | Planned | Catalogue, order, sample, worklist, result validation, critical value and report |
| HC-M13 | Radiology Information System & PACS | 3 | Basic diagnostics | Planned | Imaging order/schedule, modality worklist, reporting, DICOM/PACS and image access |
| HC-M14 | Pharmacy Management | 3 | Yes | Planned | The OPD prescription workflow emits a pending pharmacy outbox hand-off; pharmacist acknowledgement, dispensing/returns, approved formulary, batch/expiry stock, reconciliation and pharmacy workspace remain |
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

## First atomic clinical feature slices — reconciled 2026-12-01

The following feature IDs are the first decomposition of the OPD/doctor/IPD core. Statuses reflect exact repository and candidate-branch evidence as of 1 December 2026. Unmerged PRs are explicitly described as candidates and are not represented as deployed mainline functionality.

| Feature ID | Module | Feature | Current status | Implementation / evidence | Remaining acceptance |
|---|---|---|---|---|---|
| HC-M02-001 | M02 | Verified clinician identity, staff link, credential evidence and effective clinical privilege enforcement | Partial | API #184 merged; OPD signing/amendment now validates issuer+subject, active membership, one approved active staff link, current staff assignment, verified in-date credential and active approved hospital/department capability. Local #64 merged and real-Keycloak acceptance passed. | Hospital governance workflow and role-specific management UX; requester/reviewer separation; real doctor onboarding. No default role grants. |
| HC-M02-002 | M02 | Shared, reusable clinical privilege authorization | Implemented — API foundation merged | API #189 merged to `main` as `f7c228e2a560f5bb7985144d38a68e65e50f8b9a`; exact-head CI, PostgreSQL migration rehearsal and Docker integration all passed. OPD signing/amendment now use the shared service. | Keep every clinical module on this shared fail-closed authorizer; retain separate API permission and clinical capability gates. |
| HC-M05-001 | M05 | OPD encounter lifecycle: create/resume draft, identity confirmation, sign, close, cancel and amend | Partial | API OPD lifecycle and Web Clinical Workspace are implemented; API signing requires current verified clinical privilege. Web #156 regression test merged for 403 behavior (draft persists and remains unsigned). | Usable verified-doctor onboarding, end-to-end browser acceptance, diagnosis and structured order/prescription workflow. |
| HC-M05-002 | M05 / M08 | Doctor queue and Patient Chart history context | Partial | Queue-driven Clinical Workspace and permission-scoped prior OPD visit summary timeline exist. | Complete chart hub, relevant allergies/medications/diagnostics, chart sections, clinical terminology and longitudinal record. |
| HC-M05-003 | M05 / M08 | Signed electronic prescription lifecycle | Implemented — API/Web foundation and Local acceptance verified | API #188 merged as `8ccef63160d7d9d71965d6cdb1e936f6af6d8c05`; Web #157 merged as `0e4266f862b944de9facc4e1636d57a72ff11ecf`; Local #70 merged. Local run [#46637756996](https://github.com/HeapCare/HeapCare.Local/actions/runs/46637756996) passed against the exact API/Web mainline commits: nine-service Compose, real Keycloak, PostgreSQL restore, 16 Chromium and 6 Firefox + 6 WebKit tests. | Hospital clinical/pharmacy governance and production policy approval; pharmacy acknowledgement, dispense/partial dispense/returns, inventory and batch/expiry reconciliation remain separate features. The outbox event is pending hand-off only; not a dispensing or MAR integration. |
| HC-M06-001 | M06 | IPD admission, bed placement, list/detail and same-hospital transfer foundation | Partial | API admission/list/detail/initial placement/transfer endpoints and PostgreSQL persistence exist; all dedicated IPD permissions remain ungranted. | User-facing admission desk, bed readiness/reservation, concurrency acceptance, cancellation/discharge and hospital-approved role policy. |
| HC-M06-002 | M05 / M06 | OPD-linked admission request, separate approval and admission creation | Partial — API lifecycle and API-level Local acceptance verified; Web UI acceptance pending | Clean current-main API PR #193 adds signed/closed encounter binding, same OIDC signer enforcement, shared verified-clinician capability, separate governed request/approval permissions, reasoned request/decision history, tenant/hospital composite constraints, idempotent admission creation and no automatic bed placement. Exact-head API CI, PostgreSQL migration rehearsal and Docker integration passed. Migration generation [#46640112709](https://github.com/HeapCare/HeapCare.Api/actions/runs/46640112709) passed 36 unit + 313 integration tests. Local #71 run [#46643640874](https://github.com/HeapCare/HeapCare.Local/actions/runs/46643640874) verified the API request/approval lifecycle with real Keycloak against exact API `0b6008856490d1a5e0320f5cc2aed8f749126e08`; it used Web #158 `9193eab2ba4d7773ad785e563de86dba317b7bd3` and passed nine-service Compose, PostgreSQL restore (48 tables), 16 Chromium, 6 Firefox and 6 WebKit tests. | API #193 and Local #71 remain open and unmerged; Web #159 is the dependent Draft UI candidate. Initial integrated run [#46654767236](https://github.com/HeapCare/HeapCare.Local/actions/runs/46654767236) failed because patient identity was not confirmed. The next run [#46657705438](https://github.com/HeapCare/HeapCare.Local/actions/runs/46657705438) passed doctor submission but its coordinator response listener was registered after the hidden admissions component had already loaded. Web head `d35fc3cc4669ffc0d40446422ce05f02c4722170` and Local head `d27e19930494e3e86c698a381fb7b5ec87f66499` contain both test fixes; new Local run [#46659233853](https://github.com/HeapCare/HeapCare.Local/actions/runs/46659233853) must pass before the UI journey is accepted. Retain ungranted baseline roles, obtain the hospital-approved request/reviewer role matrix and clinical policy approval. Bed placement remains a separate operation. |
| HC-M06-003 | M06 / M09 | Nursing assessments, observations, handover and medication administration record | Planned | Retained in master scope; no claim of production-ready nursing/MAR. | Hospital nursing policy, assigned-workspace UX, active medication orders, administration/exception states, audit and clinical acceptance. |
| HC-M06-004 | M05 / M06 | Doctor admission request and IPD admission-desk user workflows | Partial — Web candidate CI verified; Local real-Keycloak integration pending | Web #159 head `d35fc3cc4669ffc0d40446422ce05f02c4722170` adds the signed/closed-encounter doctor request panel and permission-gated admission desk, reasoned approve/reject controls, scoped request list and identity-minimizing queue. Its E2E test now confirms hospital patient identity and listens for the coordinator request list before sign-in/context selection because the admissions component fetches on mount while hidden. Build/test and browser checks are still being re-run on the new exact head. The initial Local integrated browser run [#46654767236](https://github.com/HeapCare/HeapCare.Local/actions/runs/46654767236) exposed the missing identity confirmation; the next run [#46657705438](https://github.com/HeapCare/HeapCare.Local/actions/runs/46657705438) passed doctor request submission but failed a late coordinator response listener; the snapshot showed the request already loaded and identity withheld. | Exact-ref Local/real-Keycloak acceptance against API #193 + Web #159 must pass, including requester/coordinator roles, own/scoped visibility, authorization denial, required decision reason, audit attribution and zero automatic bed placement. Current Local head `d27e19930494e3e86c698a381fb7b5ec87f66499` is being validated by run [#46659233853](https://github.com/HeapCare/HeapCare.Local/actions/runs/46659233853). Keep baseline roles unchanged and bed placement independent; hospital role-policy approval and protected-main review are still required. |
| HC-M14-001 | M14 | Pharmacy validation, dispensing, partial fulfilment, returns and stock traceability | Planned | Signed e-prescription creates a pending pharmacy outbox hand-off only; pharmacy acknowledgement, validation, dispensing and stock operations are not implemented. | Approved formulary, pharmacy role matrix, acknowledgement/rejection, full/partial dispense, returns, batch/expiry stock and reconciliation. |

### Evidence and status rules for these slices

- API #184 + Local #64 prove the clinical authorization gate and the synthetic positive OPD signing path; they do not prove a full production doctor onboarding or prescription journey.
- Web #156 proves the browser component preserves an unsigned draft after server-side signing denial; it does not prove an authorized clinician can sign through a full browser E2E journey.
- API #189 is merged with exact-head CI, PostgreSQL migration rehearsal and Docker checks passing; downstream clinical modules must reuse the shared authorization service.
- Superseded stacked API #190 and Local #67 were closed. Clean API #193 and Local #71 carry the API-level admission-request slice as open, unmerged review candidates; Web #159 is the dependent UI draft. The combined real-Keycloak UI acceptance remains pending; the latest browser rerun is checking the coordinator mount-time list request after the doctor-side request test passed. No existing system-role permissions are expanded.
- IPD request/approval permissions are assignable only through explicit governed custom roles in the feature implementation and remain absent from the five baseline system roles. Runtime/production activation and any broader IPD permission matrix remain subject to hospital approval; clinical capability verification stays an independent gate.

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
