# HeapCare Master Feature Register

**Baseline:** 2026-12-02  
**Authority:** [Enterprise Master Product Roadmap](enterprise-master-roadmap.md)  
**Master tracker:** [HeapCare.Doc #268](https://github.com/HeapCare/HeapCare.Doc/issues/268)

## Evidence-based progress snapshot — 2 December 2026

The 40-module register currently reports **13 Partial, 25 Planned, and 2 Deferred / optional**. No broad module group is marked `Implemented — verified`. These counts are module maturity labels, not feature completion percentages.

The register contains **13 atomic feature rows so far**. This is only the first decomposition of the OPD/doctor/IPD/pharmacy core; the remaining requirements across all 40 modules still need atomic feature IDs, acceptance criteria and evidence. Do not infer that these first 13 rows represent all planned work or calculate a product-wide completion percentage from them.

Latest vertical-slice checkpoints:
- **OPD e-prescription foundation:** API #188, Web #157 and Local #70 are merged. Local #46637756996 passed the exact mainline real-Keycloak workflow and restore smoke. This proves prescription draft/sign/cancel/reissue and pending pharmacy outbox only—not pharmacy acknowledgement, dispensing, stock/MAR or clinical/pharmacy sign-off.
- **OPD-linked IPD admission request and coordinator desk:** API #193, Web #163 and Local #71 are merged. This slice supports signed-encounter request, reasoned decisions, requester cancel/resubmit and separate coordinator approve/reject; approval creates an inpatient episode but never automatically places a bed. Dedicated request/approval permissions remain absent from baseline system roles pending hospital policy.
- **Clinician governance workspace:** API #196, Web #160 and Local #73 are merged. API permission/delegation primitives, opaque tenant identity lookup and Staff identity/credential/privilege review workspace passed exact API/Web/Local CI and real-Keycloak dual-control acceptance. Local #46783991203 passed 22 Chromium, 6 Firefox and 6 WebKit; artifact [15558112246](https://github.com/HeapCare/HeapCare.Local/actions/runs/46783991203/artifacts/15558112246). Credential source/SOP and hospital governance approval remain separate gates.
- **Patient-context safety:** Web #161 is merged. It clears old patient identity/history/notes on encounter and queue context changes and invalidates pending responses. Exact CI [#46778494027](https://github.com/HeapCare/HeapCare.Web/actions/runs/46778494027) passed.
- **Historical signed-note read:** API #197 (46fdd6237f55338efbce8fa89a2c898afdb0100d) and Web #164 (fa6694e6d32a7697004049f3d0a9b36878c28df1) are merged. The server enforces patient.identity.read + encounter.read on the same assignment, exact hospital/patient/department scope, Signed/Closed-only access and a minimized response without patient, queue or clinician identity keys. API CI passed 36 unit + 317 integration tests; Web CI passed 30 test files / 235 tests, 25 browser E2E, Docker/CSP and Firefox/WebKit.
- **Single-owner IPD panel:** Web #168 (75a9294d01d489c79aed0afbcaf9a018b57d2227) is merged. The application shell owns the single admission-request panel; ClinicalWorkspace reports the encounter only after identity confirmation and the app rechecks tenant, hospital, permission and session. Exact CI passed 30 test files / 238 tests, 25 E2E, Docker/CSP and Firefox/WebKit.
- **Final current-mainline acceptance:** Local #74 (a25737360d7fc5ac8bfbe273ca51640c8aec2c2e) is merged. Both PR [#46799144176](https://github.com/HeapCare/HeapCare.Local/actions/runs/46799144176) and push [#46799137753](https://github.com/HeapCare/HeapCare.Local/actions/runs/46799137753) passed on API #197/Web #168 exact merge SHAs: nine-service Compose, real-Keycloak multi-tenant persistence, PostgreSQL logical backup/restore of 48 application tables, 24 Chromium, 6 Firefox, 6 WebKit, reports/screenshots and cleanup. Artifacts [15565961805](https://github.com/HeapCare/HeapCare.Local/actions/runs/46799144176/artifacts/15565961805) and [15566480791](https://github.com/HeapCare/HeapCare.Local/actions/runs/46799137753/artifacts/15566480791).
- **Release boundary:** These are technical implementation/automation results, not hospital UAT, credential-source SOP approval, clinical-policy approval, regulatory conformance, production DR or go-live approval. Bed lifecycle, nursing/MAR, discharge, pharmacy acknowledgement/dispensing, broader longitudinal chart and approved IPD requester/reviewer role policy remain incomplete.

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
| HC-M02 | User, Identity & Access Management | 1 | Yes | Partial | OIDC, memberships and scoped roles plus clinician identity/credential/privilege governance permissions and Staff review workspace are merged; real-Keycloak acceptance passed. Identity lifecycle, access review, MFA/PAM and approved governance/credential policy remain |
| HC-M03 | Patient Registration & MPI | 1 | Yes | Partial | Registration and hospital MRN foundations exist; duplicate lifecycle, reviewed merge, consent, guardians, verification and approved cross-hospital access remain |
| HC-M04 | Appointment & Scheduling Management | 1 | Yes | Partial | Provider availability, appointments and queue foundation exist; complete scheduling, waitlist, reminder, no-show and concurrency acceptance remain |
| HC-M05 | OPD Management | 1 | Yes | Partial | Check-in, queue, encounter, e-prescription and patient-context-safe Clinical Workspace are merged; API #197 provides composite-authorized minimal historical-note reads and Web #164 viewer is in final CI. Verified doctor onboarding UX, structured diagnosis and complete OPD remain |
| HC-M06 | IPD Management | 2 | Yes | Partial | Admission/list/detail/bed assignment/transfer foundation plus OPD-linked admission request/approval and doctor/coordinator workspaces are merged; Local exact-ref IPD acceptance passed. Bed lifecycle, nursing/doctor UI, discharge and approved requester/reviewer role matrix remain |
| HC-M07 | Emergency & Trauma Management | 2 | Hospital-dependent | Planned | Emergency registration, triage, trauma, MLC, urgent orders and transfer workflow |
| HC-M08 | EMR/EHR | 1–2 | Yes | Partial | Patient Chart metadata timeline and API minimized signed/closed historical-note read are merged; Web read-only historical-note panel is in final CI. Longitudinal record, problem/allergy/medication lists, terminology, documents and governed signatures remain |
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

## First atomic clinical feature slices — reconciled 2026-12-02

The following feature IDs are the first decomposition of the OPD/doctor/IPD core. Statuses reflect exact repository mainline and current PR evidence as of 2 December 2026. Unmerged PRs are explicitly described as candidates and are not represented as deployed mainline functionality.

| Feature ID | Module | Feature | Current status | Implementation / evidence | Remaining acceptance |
|---|---|---|---|---|---|
| HC-M02-001 | M02 | Verified clinician identity, staff link, credential evidence and effective clinical privilege enforcement | Partial | API #184 merged; OPD signing/amendment now validates issuer+subject, active membership, one approved active staff link, current staff assignment, verified in-date credential and active approved hospital/department capability. Local #64 merged and real-Keycloak acceptance passed. | Hospital governance workflow and role-specific management UX; requester/reviewer separation; real doctor onboarding. No default role grants. |
| HC-M02-002 | M02 | Shared, reusable clinical privilege authorization | Implemented — API foundation merged | API #189 merged to `main` as `f7c228e2a560f5bb7985144d38a68e65e50f8b9a`; exact-head CI, PostgreSQL migration rehearsal and Docker integration all passed. OPD signing/amendment now use the shared service. | Keep every clinical module on this shared fail-closed authorizer; retain separate API permission and clinical capability gates. |
| HC-M02-003 | M02 | Clinician governance workspace for identity links, credential evidence and effective-dated privilege review | Mainline implementation and real-Keycloak acceptance verified | API #196 (`68d2d09977d01930e4cc9bf0ca82f44641c1a8c1`), Web #160 (`418048630e9c3e9113b4ede543db5a7acb0b5bf6`) and Local #73 (`2eb05126d2261ade65cc4a67d1700ef24aae7d5b`) are merged. Local #46783991203 passed the nine-service real-Keycloak workflow, PostgreSQL backup/restore, 22 Chromium, 6 Firefox and 6 WebKit; artifact [15558112246](https://github.com/HeapCare/HeapCare.Local/actions/runs/46783991203/artifacts/15558112246). Governed permissions are delegable only through controlled custom roles and no baseline system role gains signing/privilege powers. | Complete source/SOP verification for credential evidence, approved hospital governance policy, access review/lifecycle and qualified clinical acceptance; do not imply production activation. |
| HC-M05-001 | M05 | OPD encounter lifecycle: create/resume draft, identity confirmation, sign, close, cancel and amend | Partial | API OPD lifecycle and Web Clinical Workspace are implemented; API signing requires current verified clinical privilege. Web #156 regression test merged for 403 behavior (draft persists and remains unsigned). Web #161 adds immediate patient-context clearing on encounter/queue context switches and a failed-open regression test; exact Web CI passed on head `6b93ed2d79637142086dc19af47c096ec1cfd0b3`. | Usable verified-doctor onboarding, full patient-chart context, manual hospital workflow acceptance, diagnosis and structured order/prescription workflow. |
| HC-M05-002 | M05 / M08 | Doctor queue and Patient Chart history context | Partial | Queue-driven Clinical Workspace, safe patient-context switch and permission-scoped visit summary timeline exist; historical-note endpoint and read-only UI are merged. | Complete chart hub, relevant allergies/medications/diagnostics, chart sections, clinical terminology and longitudinal record. |
| HC-M05-004 | M05 / M08 | Read-only access to previous signed/closed OPD encounter notes from Patient Chart | Mainline implementation and Local acceptance verified | API #197 merged as 46fdd6237f55338efbce8fa89a2c898afdb0100d; Web #164 merged as fa6694e6d32a7697004049f3d0a9b36878c28df1. Server requires both read permissions on one active assignment, validates hospital/patient/department scope, permits only Signed/Closed and returns the minimized note payload without patient/queue/clinician identity keys. Web viewer shows prior visits only, is read-only and invalidates on patient/session/scope changes. API CI passed 36 unit + 317 integration; Web CI passed 30 files / 235 tests plus 25 browser E2E. | Broader longitudinal Chart, relevant allergies/medications/diagnostics, terminology and hospital UAT. |
| HC-M05-005 | M05 | Structured diagnosis capture and encounter-linked terminology | Planned — terminology/governance design next | No diagnosis catalogue, code selection or encounter diagnosis write workflow is claimed in mainline. This is the next P0-B implementation slice. | Approve terminology source/version, local display/alias policy, primary/secondary and encounter status rules, authoring/signature/audit behaviour, correction/amendment behaviour and role/scope requirements before seeding or accepting codes. Do not hard-code sample clinical diagnoses or auto-select values. |
| HC-M05-003 | M05 / M08 | Signed electronic prescription lifecycle | Implemented — API/Web foundation and Local acceptance verified | API #188 merged as `8ccef63160d7d9d71965d6cdb1e936f6af6d8c05`; Web #157 merged as `0e4266f862b944de9facc4e1636d57a72ff11ecf`; Local #70 merged. Local run [#46637756996](https://github.com/HeapCare/HeapCare.Local/actions/runs/46637756996) passed against the exact API/Web mainline commits: nine-service Compose, real Keycloak, PostgreSQL restore, 16 Chromium and 6 Firefox + 6 WebKit tests. | Hospital clinical/pharmacy governance and production policy approval; pharmacy acknowledgement, dispense/partial dispense/returns, inventory and batch/expiry reconciliation remain separate features. The outbox event is pending hand-off only; not a dispensing or MAR integration. |
| HC-M06-001 | M06 | IPD admission, bed placement, list/detail and same-hospital transfer foundation | Partial | API admission/list/detail/initial placement/transfer endpoints and PostgreSQL persistence exist; all dedicated IPD permissions remain ungranted. | User-facing admission desk, bed readiness/reservation, concurrency acceptance, cancellation/discharge and hospital-approved role policy. |
| HC-M06-002 | M05 / M06 | OPD-linked admission request, separate approval and admission creation | Mainline technical workflow verified — hospital-policy gate pending | API #193, Web #163 and Local #71 are merged. The API implements signed/closed encounter binding, same OIDC signer enforcement, separate governed request/approval permissions, reasoned request/decision history, requester cancellation, tenant/hospital constraints, idempotent admission creation and no automatic bed placement. Exact API CI passed 36 unit + 314 integration tests, PostgreSQL migration rehearsal and Docker; Local #71 real-Keycloak browser acceptance passed on the exact feature refs. Local #74 also passed the merged IPD/governance refs (24 Chromium, 6 Firefox, 6 WebKit). | Preserve dedicated permissions absent from the five baseline roles until the hospital approves requester/reviewer matrix and clinical policy. Approval creates an inpatient episode only; bed placement remains separate. |
| HC-M06-003 | M06 / M09 | Nursing assessments, observations, handover and medication administration record | Planned | Retained in master scope; no claim of production-ready nursing/MAR. | Hospital nursing policy, assigned-workspace UX, active medication orders, administration/exception states, audit and clinical acceptance. |
| HC-M06-004 | M05 / M06 | Doctor admission request and IPD admission-desk user workflows | Mainline technical workflow verified — hospital-policy gate pending | Web #163 and Local #71 are merged. Web #168 centralizes the request panel in the app workspace so one active, identity-confirmed signed encounter is the sole owner; Local #74 exact-mainline runs #46799144176/#46799137753 passed request/cancel/resubmit and separate coordinator approval with 24 Chromium, 6 Firefox and 6 WebKit tests. PostgreSQL restore verified 48 application tables; artifacts [15565961805](https://github.com/HeapCare/HeapCare.Local/actions/runs/46799144176/artifacts/15565961805) and [15566480791](https://github.com/HeapCare/HeapCare.Local/actions/runs/46799137753/artifacts/15566480791). | Hospital-approved requester/reviewer role matrix and clinical policy remain required before production activation. Bed placement remains independent. |
| HC-M14-001 | M14 | Pharmacy validation, dispensing, partial fulfilment, returns and stock traceability | Planned | Signed e-prescription creates a pending pharmacy outbox hand-off only; pharmacy acknowledgement, validation, dispensing and stock operations are not implemented. | Approved formulary, pharmacy role matrix, acknowledgement/rejection, full/partial dispense, returns, batch/expiry stock and reconciliation. |

### Evidence and status rules for these slices

- API #184 + Local #64 prove the clinical authorization gate and synthetic positive OPD signing path; they do not prove full production doctor onboarding or prescription journey.
- Web #156 proves the browser component preserves an unsigned draft after server-side signing denial; an authorized end-to-end doctor journey remains part of P0-B.
- API #189 is merged with exact-head CI, PostgreSQL migration rehearsal and Docker checks passing; downstream clinical modules must reuse the shared fail-closed authorizer.
- API #193/Web #163/Local #71, API #196/Web #160/Local #73, Web #161, API #197/Web #164, Web #168 and Local #74 are merged. Their current mainline state and evidence are captured in the atomic rows and checkpoint above.
- The full historical-note experience now has the composite-authorized minimized API, read-only timeline action and single app-owned panel. Local #74 verifies the merged workflow end-to-end against exact API/Web mainline SHAs.
- IPD request/approval and clinician-governance permissions remain absent from the five baseline system roles. Runtime/production activation and expanded role matrices remain subject to hospital approval; clinical identity, credential and privilege checks stay independent gates.
- The next OPD increment is structured diagnosis. No local diagnosis codes or defaults are introduced before the terminology source/version, aliasing, primary/secondary and correction/audit policies are approved.

### HC-M40 — Accessibility, multilingual UX and role-based workflows

| Feature ID | Module | Feature | Current status | Implementation / evidence | Remaining acceptance |
|---|---|---|---|---|---|
| HC-M40-001 | M40 | Role-aware landing, task-group navigation and permission-filtered workspace discovery | Mainline implementation and exact-head Web CI verified | Web #171 merged as `5495631eb734c75bedb5df49c66d50ca517b9db3` selects an authorized first workspace using membership role plus effective scoped permissions. Web #172 merged as `b1937f036e92bb8522ef94a77eff1d44fec25ad0` groups existing routes into Patient journey, Clinical care, Hospital operations, Administration and Platform with responsive wrapping and role-profile E2E. Web #174 merged as `a5141a8c72f6ebeb921049281463ea11f3b6e62f` adds role-prioritized, capability-filtered Overview starting shortcuts. Exact-head build/test, browser E2E, Docker smoke, Firefox/WebKit accessibility smoke passed for #174. | Complete role-specific live worklists with real task data, patient/encounter context handoffs, first-run guidance, moderated hospital usability, manual WCAG 2.2 AA and tablet/mobile review. Navigation shortcuts are not a live task queue. |
| HC-M40-002 | M40 / M04 / M03 | Explain the OPD patient journey from registration/search to appointment or walk-in and queue | Mainline merged — exact-head Web CI verified | Web #173 merged as `d2881ff6f8477c2adc85bf86570c415d18215a18`. Shared journey progress spans Patient Registration, Reception, Appointment Booking and Queue; state derives from existing selected-patient, appointment and queue context. It preserves separate appointment/check-in/walk-in states, offers one state-appropriate Reception action, keeps registration-to-Reception hand-off explicit and distinguishes read-only queue access from walk-in authority. Exact PR + push CI passed on head `a094f57e5106f9b37e23483090c086073e181f30`: build/unit tests, full Chromium browser E2E including the staff-assisted OPD journey, Docker/CSP smoke and Firefox/WebKit accessibility smoke. | Manual first-time receptionist usability sessions and manual WCAG 2.2 AA / tablet-mobile evaluation remain open. No new API permissions or clinical policy were introduced. |
| HC-M40-003 | M40 / M05 / M02 / M06 | Explain the doctor journey across assigned clinical work, patient identity confirmation and consultation lifecycle | Mainline implementation and Web CI verified | Web #175 merged as `2709255f6c45c90b3925317eea9611eb2fe9b7cf`. Clinical Workspace reflects actual queue loading/empty/work counts, explicit patient identity confirmation, review-only vs draft-only vs signing capability, server-side clinician identity/current credential/hospital-department privilege checks, and distinct Signed/Closed/Cancelled states. It explains admission as a separate authorized request/approval/bed-placement workflow. Exact PR-head CI #46845940250 and post-merge mainline CI #46859844046 passed build/tests, Docker/CSP and Firefox/WebKit accessibility smoke. | Manual doctor usability, real hospital governance review, clinician onboarding validation and full manual WCAG 2.2 AA remain open. No clinical privilege or unsupported clinical action was added. |
| HC-M40-004 | M40 / M02 / M03 / M05 | Verify OPD and Clinical journey guide visibility against persisted role assignments with real Keycloak | Web implementation merged — Local real-Keycloak acceptance in progress | Web #176 merged as `b62110c25fed1e87c6c0bae214ba4a597472693f`. The real-Keycloak six-role suite verifies PatientRegistrar sees the OPD guide, ClinicalUser sees the clinical guide and safe empty-worklist state, and FacilityViewer sees neither unauthorized guide. Exact Web PR + push CI #46860625744 / #46860584744 passed build/unit tests, browser suite, Docker/CSP smoke and Firefox/WebKit accessibility baseline. Local #76 PR run #46861166446 is exercising the nine-service stack, real Keycloak, PostgreSQL restore and Chromium/Firefox/WebKit against current API/Web main; result pending. | Require Local #76 exact-head real-Keycloak and browser acceptance to finish green. Manual hospital user testing and clinical authorization review remain separate. No new API permissions or role grants were added. |

---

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
