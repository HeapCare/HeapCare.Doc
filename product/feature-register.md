# HeapCare Master Feature Register

**Baseline:** 2026-12-02  
**Authority:** [Enterprise Master Product Roadmap](enterprise-master-roadmap.md)  
**Master tracker:** [HeapCare.Doc #268](https://github.com/HeapCare/HeapCare.Doc/issues/268)

## Evidence-based progress snapshot — 2 December 2026

The 40-module register currently reports **13 Partial, 25 Planned, and 2 Deferred / optional**. No broad module group is marked `Implemented — verified`. These counts are module maturity labels, not feature completion percentages.

The register contains **11 atomic feature rows so far**. This is only the first decomposition of the OPD/doctor/IPD/pharmacy core; the remaining requirements across all 40 modules still need atomic feature IDs, acceptance criteria and evidence. Do not infer that these 11 rows represent all planned work or calculate a product-wide completion percentage from them.

Latest vertical-slice checkpoints:
- **OPD e-prescription foundation:** API #188, Web #157 and Local #70 are merged. Local run [#46637756996](https://github.com/HeapCare/HeapCare.Local/actions/runs/46637756996) passed the nine-service real-Keycloak workflow, PostgreSQL logical backup/restore, 16 Chromium tests and 6 tests each on Firefox and WebKit. This proves the implemented draft/sign/cancel/reissue and pending pharmacy-outbox foundation only—not pharmacy acknowledgement, dispensing, stock/MAR or clinical/pharmacy sign-off.
- **OPD-linked IPD admission request:** Latest exact-ref candidate passes end-to-end. API #193 `798c72b141186c94e06a33d8ff5b6fa499a2e6b4` passed 36 unit + 314 integration tests, Docker and PostgreSQL migration rehearsal; includes reasoned coordinator rejection with audit, repeated rejection 409 and zero admission creation. Web #159 `7cda016f31024d3f6d79a02819e8f10db3cbc613` passed build/component/Chromium/Docker-CSP/Firefox/WebKit checks. Local #71 `1884aef3725f9b1ceda02dbd3250761b16f26c3a` passed push [#46668028080](https://github.com/HeapCare/HeapCare.Local/actions/runs/46668028080) and PR [#46668043237](https://github.com/HeapCare/HeapCare.Local/actions/runs/46668043237): real-Keycloak doctor request → reasoned cancel while Pending → replacement request → separate coordinator approval; 18 Chromium, 6 Firefox and 6 WebKit tests; appointment booking and keyboard role-revoke regression checks; PostgreSQL logical restore; PASSED notes and browser reports/screenshots. Artifact [heapcare-real-oidc-qa-46668028080](https://github.com/HeapCare/HeapCare.Local/actions/runs/46668028080/artifacts/15501125901).
- **Clinician governance workspace (unmerged candidate):** API #194 `41e09ea7fc4977dd317d44646d077f627d50e99f` passed API CI, Docker and PostgreSQL migration rehearsal. Combined API #195 has been cleanly rebased onto current IPD head `798c72b141186c94e06a33d8ff5b6fa499a2e6b4`; new exact head `20d1af0e298b88e2ce805636466cf360305f339e` is one commit ahead/zero behind the IPD base and its API CI [#46780661674](https://github.com/HeapCare/HeapCare.Api/actions/runs/46780661674) passed build, EF model-drift detection, 36 unit + 316 integration tests (zero failures). Local #72 was repinned to this new API SHA plus Web #160 `7df54c131174b96acc77266811ed87ff9f3c6470`; the new Local exact-ref acceptance is queued/running on Local head `09b30e68ec5a6b4899bc47a6c8bdda5a5d83fede` [run #46781485491](https://github.com/HeapCare/HeapCare.Local/actions/runs/46781485491). Previous Local #72 run [#46780184856](https://github.com/HeapCare/HeapCare.Local/actions/runs/46780184856) passed on the earlier combined API head `14efe340d840ba486e8a08d22a8c63fb4d0a7c9b`: nine-service Docker stack, persisted real-Keycloak multi-tenant workflows, PostgreSQL backup/restore, 22 Chromium, 6 Firefox and 6 WebKit tests, artifact [15556862865](https://github.com/HeapCare/HeapCare.Local/actions/runs/46780184856/artifacts/15556862865). The Local PR-triggered mirror for that earlier SHA [#46780193041](https://github.com/HeapCare/HeapCare.Local/actions/runs/46780193041) is still in progress. The new API SHA must pass Local acceptance before the combined PR is made Ready. All changes remain unmerged; clinical policy approval and production enablement are not implied.
- **Clinical workspace patient-context safety:** Web #161 `6b93ed2d79637142086dc19af47c096ec1cfd0b3` clears the previous patient identity, visit history and note state immediately during encounter/department/date switches, invalidates pending history requests and keeps encounter-open errors visible in the queue workspace. Regression test covers a failed second encounter load. Exact Web CI [#46778494027](https://github.com/HeapCare/HeapCare.Web/actions/runs/46778494027) passed build/test, Chromium E2E/Docker smoke, Firefox and WebKit accessibility smoke. PR #161 is Ready for review and unmerged.
- **Release boundary:** The request/approval, requester cancel/resubmit and reviewer reject/approve technical workflows have passed exact-ref API/Web/Local acceptance. Dedicated IPD request/approval permissions remain absent from the five baseline system roles; hospital-approved requester/reviewer role matrix and clinical-policy approval remain pending. Nursing/MAR, bed readiness/reservation/override, inpatient cancellation/discharge, hospital UAT and production activation remain incomplete.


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
| HC-M02 | User, Identity & Access Management | 1 | Yes | Partial | OIDC, memberships and scoped-role foundations exist; clinician identity/credential/privilege foundations are merged and a dedicated Staff governance workspace has passed exact-ref Local acceptance on open PR candidates; identity lifecycle, access review, MFA/PAM and approved governance policy remain |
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

## First atomic clinical feature slices — reconciled 2026-12-02

The following feature IDs are the first decomposition of the OPD/doctor/IPD core. Statuses reflect exact repository and candidate-branch evidence as of 2 December 2026. Unmerged PRs are explicitly described as candidates and are not represented as deployed mainline functionality.

| Feature ID | Module | Feature | Current status | Implementation / evidence | Remaining acceptance |
|---|---|---|---|---|---|
| HC-M02-001 | M02 | Verified clinician identity, staff link, credential evidence and effective clinical privilege enforcement | Partial | API #184 merged; OPD signing/amendment now validates issuer+subject, active membership, one approved active staff link, current staff assignment, verified in-date credential and active approved hospital/department capability. Local #64 merged and real-Keycloak acceptance passed. | Hospital governance workflow and role-specific management UX; requester/reviewer separation; real doctor onboarding. No default role grants. |
| HC-M02-002 | M02 | Shared, reusable clinical privilege authorization | Implemented — API foundation merged | API #189 merged to `main` as `f7c228e2a560f5bb7985144d38a68e65e50f8b9a`; exact-head CI, PostgreSQL migration rehearsal and Docker integration all passed. OPD signing/amendment now use the shared service. | Keep every clinical module on this shared fail-closed authorizer; retain separate API permission and clinical capability gates. |
| HC-M02-003 | M02 | Clinician governance workspace for identity links, credential evidence and effective-dated privilege review | API CI passed — Local exact-ref acceptance on clean rebase pending | API #194 adds seven governed permission codes and the authorized opaque account identity key without baseline system-role grants. Combined API #195 is now cleanly rebased onto latest IPD API #193 head `798c72b141186c94e06a33d8ff5b6fa499a2e6b4` at `20d1af0e298b88e2ce805636466cf360305f339e`; exact-head API CI [#46780661674](https://github.com/HeapCare/HeapCare.Api/actions/runs/46780661674) passed 36 unit + 316 integration tests, build and EF model-drift checks (zero failures). Web #160 passed 219 unit/component tests, production build, Docker smoke and browser/accessibility checks. Previous Local #72 run [#46780184856](https://github.com/HeapCare/HeapCare.Local/actions/runs/46780184856) passed real-Keycloak clinician governance workflows, nine-service stack, PostgreSQL backup/restore, 22 Chromium, 6 Firefox and 6 WebKit on the previous API #195 head; artifact [15556862865](https://github.com/HeapCare/HeapCare.Local/actions/runs/46780184856/artifacts/15556862865). Local #72 now pins the clean rebased API #195 SHA and Web #160; its final exact-ref run [#46781485491](https://github.com/HeapCare/HeapCare.Local/actions/runs/46781485491) is queued/running on Local head `09b30e68ec5a6b4899bc47a6c8bdda5a5d83fede`. | Complete exact-ref Local #72 acceptance against API #195 `20d1af0…`, then review API #193/#194, Web #160 and Local #72 in dependency order. Keep baseline grants unchanged; credential evidence source/SOP, hospital governance approval and production activation remain separate gates. |
| HC-M05-001 | M05 | OPD encounter lifecycle: create/resume draft, identity confirmation, sign, close, cancel and amend | Partial | API OPD lifecycle and Web Clinical Workspace are implemented; API signing requires current verified clinical privilege. Web #156 regression test merged for 403 behavior (draft persists and remains unsigned). Web #161 adds immediate patient-context clearing on encounter/queue context switches and a failed-open regression test; exact Web CI passed on head `6b93ed2d79637142086dc19af47c096ec1cfd0b3`. | Usable verified-doctor onboarding, full patient-chart context, manual hospital workflow acceptance, diagnosis and structured order/prescription workflow. |
| HC-M05-002 | M05 / M08 | Doctor queue and Patient Chart history context | Partial | Queue-driven Clinical Workspace and permission-scoped prior OPD visit summary timeline exist. | Complete chart hub, relevant allergies/medications/diagnostics, chart sections, clinical terminology and longitudinal record. |
| HC-M05-003 | M05 / M08 | Signed electronic prescription lifecycle | Implemented — API/Web foundation and Local acceptance verified | API #188 merged as `8ccef63160d7d9d71965d6cdb1e936f6af6d8c05`; Web #157 merged as `0e4266f862b944de9facc4e1636d57a72ff11ecf`; Local #70 merged. Local run [#46637756996](https://github.com/HeapCare/HeapCare.Local/actions/runs/46637756996) passed against the exact API/Web mainline commits: nine-service Compose, real Keycloak, PostgreSQL restore, 16 Chromium and 6 Firefox + 6 WebKit tests. | Hospital clinical/pharmacy governance and production policy approval; pharmacy acknowledgement, dispense/partial dispense/returns, inventory and batch/expiry reconciliation remain separate features. The outbox event is pending hand-off only; not a dispensing or MAR integration. |
| HC-M06-001 | M06 | IPD admission, bed placement, list/detail and same-hospital transfer foundation | Partial | API admission/list/detail/initial placement/transfer endpoints and PostgreSQL persistence exist; all dedicated IPD permissions remain ungranted. | User-facing admission desk, bed readiness/reservation, concurrency acceptance, cancellation/discharge and hospital-approved role policy. |
| HC-M06-002 | M05 / M06 | OPD-linked admission request, separate approval and admission creation | Technical workflow verified — open PRs/review and hospital-policy gate pending | API #193 implements signed/closed encounter binding, same OIDC signer enforcement, shared verified-clinician capability, separate governed request/approval permissions, reasoned request/decision history, requester cancellation, tenant/hospital composite constraints, idempotent admission creation and no automatic bed placement. Exact API CI passed 36 unit + 314 integration tests, PostgreSQL migration rehearsal and Docker integration; rejection test verifies reviewer attribution, terminal Rejected, repeat 409, audit and no admission created. Local #71 exact-ref push #46668028080 and PR #46668043237 passed full real-Keycloak cancel/resubmit/approval browser workflow against API `798c72b141186c94e06a33d8ff5b6fa499a2e6b4`, Web `7cda016f31024d3f6d79a02819e8f10db3cbc613` and Local `1884aef3725f9b1ceda02dbd3250761b16f26c3a`; 18 Chromium, 6 Firefox, 6 WebKit. | API #193, Web #159 and Local #71 remain open/unmerged review candidates. Preserve dedicated permissions absent from the five baseline roles until hospital-approved requester/reviewer matrix and clinical policy are accepted. Approval creates an inpatient episode only; bed placement remains separate. Protected-main review remains an admin gate. |
| HC-M06-003 | M06 / M09 | Nursing assessments, observations, handover and medication administration record | Planned | Retained in master scope; no claim of production-ready nursing/MAR. | Hospital nursing policy, assigned-workspace UX, active medication orders, administration/exception states, audit and clinical acceptance. |
| HC-M06-004 | M05 / M06 | Doctor admission request and IPD admission-desk user workflows | Technical workflow verified — open PR/review and hospital-policy gate pending | Web #159 exact head `7cda016f31024d3f6d79a02819e8f10db3cbc613` delivers signed-encounter request, patient identity confirmation, required-reason requester cancellation while Pending, retained terminal history, resubmission, permission-gated admission desk and reason-required approve/reject controls. New rejection component test enforces reason and avoids implying an admission was created. Exact Web tests/accessibility passed. Local #71 exact-ref acceptance [#46668028080](https://github.com/HeapCare/HeapCare.Local/actions/runs/46668028080) + PR [#46668043237](https://github.com/HeapCare/HeapCare.Local/actions/runs/46668043237) passed request/cancel/resubmit/separate coordinator approval, 18 Chromium, 6 Firefox, 6 WebKit, appointment booking and keyboard focus regression, audit and zero bed placement assertions. Artifact [heapcare-real-oidc-qa-46668028080](https://github.com/HeapCare/HeapCare.Local/actions/runs/46668028080/artifacts/15501125901) contains notes and reports. | Review/merge API #193, Web #159 and Local #71 through protected-main review. Do not activate baseline role permissions; hospital role-policy approval is required before production enablement. Bed placement remains independent. |
| HC-M14-001 | M14 | Pharmacy validation, dispensing, partial fulfilment, returns and stock traceability | Planned | Signed e-prescription creates a pending pharmacy outbox hand-off only; pharmacy acknowledgement, validation, dispensing and stock operations are not implemented. | Approved formulary, pharmacy role matrix, acknowledgement/rejection, full/partial dispense, returns, batch/expiry stock and reconciliation. |

### Evidence and status rules for these slices

- API #184 + Local #64 prove the clinical authorization gate and the synthetic positive OPD signing path; they do not prove a full production doctor onboarding or prescription journey.
- Web #156 proves the browser component preserves an unsigned draft after server-side signing denial; it does not prove an authorized clinician can sign through a full browser E2E journey.
- API #189 is merged with exact-head CI, PostgreSQL migration rehearsal and Docker checks passing; downstream clinical modules must reuse the shared authorization service.
- Superseded stacked API #190 and Local #67 were closed. Clean API #193, Web #159 and Local #71 remain open/unmerged review candidates; exact-ref Local push [#46668028080](https://github.com/HeapCare/HeapCare.Local/actions/runs/46668028080) and PR-triggered [#46668043237](https://github.com/HeapCare/HeapCare.Local/actions/runs/46668043237) both passed the combined real-Keycloak UI acceptance. The previously pending coordinator list/browser run is no longer a blocker. No existing system-role IPD permissions are expanded.
- Clinician governance implementation is now an additional validated candidate: API #194 is the standalone governance branch; API #195 is the combined IPD/governance integration branch; Web #160 and Local #72 are the corresponding UI and real-Keycloak acceptance candidates. Local run [#46668504919](https://github.com/HeapCare/HeapCare.Local/actions/runs/46668504919) passed on the exact candidate refs. These PRs remain open/unmerged and are not production-enabled.
- IPD request/approval and clinician-governance permissions remain absent from the five baseline system roles. Runtime/production activation and expanded role matrices remain subject to hospital approval; clinical identity, credential and privilege checks stay independent gates.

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
