# HeapCare — Current Product Assessment, Completion Report and Roadmap to 100%

**Assessment date:** 2026-11-30  
**Repositories reviewed:** all 11 repositories in the HeapCare organization  
**Primary source of truth:** current `main` branches, module contracts, product roadmap, open issue register and latest merged CI evidence  
**Purpose:** distinguish delivered capability from partial foundations, gated work and explicitly deferred scope.

---

## Update — 2026-11-30

The assessment below has been reconciled with the 2026-11-30 main branches and current issue/PR state.

### Merged since the previous assessment

- **Identity M1/M2 are complete for the approved scope.** Multiple independently scoped role assignments, same-assignment authorization, lifecycle APIs, assignment history, Web administration and API/Local real-Keycloak/PostgreSQL acceptance are merged. The real-OIDC UI scenario now targets the seeded FacilityViewer membership and creates/revokes a separate Department-scoped FacilityManager assignment (Web PR #141). Legacy membership role/scope fields remain compatibility adapters; final retirement/global cutover is still a release gate.
- **M3/M4 are partially delivered, not absent.** Tenant-bound invitation persistence/API, invitation administration, local real-Keycloak acceptance, provider disable/re-enable/session handling, invitation-first People & Access and assignment-history UI are merged. People & Access now lazy-loads membership, role, invitation and department data only when opened (Web PR #140). Outbound email/password recovery remain NotConfigured; first TenantAdmin invitation/activation is blocked pending permission/delegation approval and the non-clinical/clinical system-role assignment split.
- **Web usability U0 improvements are merged.** Hospital Overview includes a permission-aware setup checklist; common disabled actions explain missing prerequisites; Billing, Queue and Appointments auto-load when the current authorized context is valid.
- **Billing print and visit isolation are delivered.** Web PRs #131–#133 and #137 merged the selected-document invoice/receipt print layouts, cross-visit isolation, multi-page A4 pagination and paid/partially-paid browser regressions. Local PR #60's integrated nine-service acceptance also verified the server-backed paid invoice/receipt print journey. HeapCare.Doc #255 is closed as completed for this operational print scope; statutory tax treatment, numbering, finance corrections and legal invoice requirements remain separate pilot decisions.
- **Patient Chart visit-history foundation is integrated.** API PR #183 (`b436f48ebaf69efd5abc4f167f8588916e956bb7`) adds a bounded, read-only OPD encounter-history endpoint. Web PR #151 (`ae06028b71944f18f1ffd4e89ed75fd7248c940f`) renders the summary-only timeline after explicit patient identity confirmation. Local PR #63 (`1bd2043521bfc616ed6e3435ebaf8f860414e656`) passed full nine-service real-Keycloak/PostgreSQL acceptance in run [#46414453533](https://github.com/HeapCare/HeapCare.Local/actions/runs/46414453533): Chromium 15/15, Firefox 6/6, WebKit 6/6, 39-table logical backup/restore, telemetry and cleanup. Doc PR #260 (`fc1379ddac8b16d8453e594518a0c8382f9ffe5b`) records the exact acceptance evidence. This is a first visit-history slice, not a complete Patient Chart.
- **Web maintainability work has started incrementally.** Web PR #152 moved the existing ClinicalWorkspace out of `src/app/App.tsx` into its own clinical feature module without changing routes, permissions, API contracts or clinical behavior. Exact-head CI run [#46417370172](https://github.com/HeapCare/HeapCare.Web/actions/runs/46417370172) passed unit tests, production build, Chromium E2E, real-OIDC suite discovery, Firefox/WebKit smoke and Docker/CSP verification. Merge commit: `d0cbc971049742d757de310f2312021e17e52d3b`.
- **Platform onboarding is now a separate Web feature.** Web PR #153 extracted the Development-only local first-install workflow from `src/app/App.tsx` into `src/features/platform/PlatformOnboarding.tsx`, preserving the one-time bootstrap secret, issuer/subject-bound initial administrator provisioning, tenant activation and first Hospital/Department sequence. Exact-head CI run [#46419376639](https://github.com/HeapCare/HeapCare.Web/actions/runs/46419376639) passed unit tests, TypeScript build, Chromium E2E, real-OIDC suite discovery, Firefox/WebKit smoke and Docker/CSP cleanup. Merge commit: `7ba9d79a728ea72bddd11711400c6283fcd75dd6`.
- **Current PR state (latest 2026-11-30 check):** zero open pull requests across the 11 HeapCare repositories. The recent sequence is merged: API #183, Web #151, Local #63, Doc #260, Web #152 and Web #153. Required exact-head checks passed for those increments.

### What did not change

- No new TenantAdmin role or system-role assignment grant has been enabled.
- No IPD permissions have been granted. IPD remains a technical API foundation with no hospital-approved positive role matrix, cancellation/discharge workflow or Web workspace.
- No FacilitySite schema or patient-sharing/scope inheritance change has been implemented.
- No doctor credential verification, clinical privilege or e-prescribing workflow has been enabled.
- No production provider, domain, mobile OTP or paid infrastructure has been selected.

### Percentage treatment

The 78% web-first and 58% full-target figures in section 2 are the **2026-11-29 weighted planning baseline**. They have not been recalculated as part of this status refresh. Do not present them as a measured 2026-11-30 completion percentage. A defensible new estimate requires reweighting the roadmap after the current product scope and approval-dependent work are frozen.

---

## 1. Executive assessment

HeapCare has a substantial and credible technical foundation. It is no longer just a starter CRUD application: it has tenant/hospital boundaries, OIDC/PKCE authentication, persisted roles and permissions, PostgreSQL-backed domain models, audited workflows, staff/provider management, patient registration/MRN, appointments, queue operations, OPD documentation and an initial billing flow. The initial IPD admission/bed-management API foundation is also present.

However, HeapCare is **not yet a complete, easily adoptable hospital operating system**, and it is not approved for a hospital pilot or production deployment. A new operator can complete the existing narrow workflows with some guidance, but must still understand several separate administration and operational concepts. The product lacks a longitudinal patient chart, mature patient-wise billing, complete identity/invitation administration, first-class branch/clinic support and a usable IPD workflow.

The correct product direction is to keep the current .NET/PostgreSQL modular platform and improve it through tested vertical slices. A large rewrite or premature split into independently deployed microservices is not justified by the current gaps.

### Current verdict

| Question | Assessment |
|---|---|
| Is the architecture a sound foundation? | **Yes. M1/M2 are complete for the approved scope; M3/M4 are partial and M5 remains gated.** |
| Can an independent hospital configure and use the implemented OPD basics? | **Technically, with administrator setup and training; usability acceptance remains incomplete.** |
| Will a first-time receptionist understand the full patient journey without help? | **Not reliably yet.** |
| Is there a usable longitudinal Patient Chart? | **Partially.** A bounded, summary-only OPD visit-history timeline is integrated after explicit identity confirmation; a persistent Patient Chart Hub and its other sections are not complete. |
| Is OPD billing a full hospital finance/billing module? | **No; it is an initial visit-linked invoice/payment/receipt baseline.** |
| Is IPD ready for hospital users? | **No. The API foundation is implemented but all IPD routes remain ungranted and workflow policy is incomplete.** |
| Can one customer tenant operate multiple hospitals? | **Yes at the current Tenant → Hospital level.** |
| Are branches/campuses/clinics first-class sites with defined access inheritance? | **No; ADR-019 / issue #198 remains open.** |
| Is identity invitation and multiple-role lifecycle complete? | **Partially. M1/M2 are complete for the approved scope; M3/M4 remain partial and first TenantAdmin onboarding is approval-gated.** |
| Is the product production or hospital-pilot approved? | **No. Local development/automated acceptance is not production or clinical sign-off.** |

---

## 2. Previous weighted completion estimate (2026-11-29; not recalculated)

There is no single objective percentage in the repositories. Code-line counts, number of merged PRs and passing CI jobs do not measure product completeness. The estimates below are **scope-weighted planning estimates**, not measured facts.

**78% — foundational web-first roadmap (previous estimate)**

**58% — full HeapCare target including current deferrals (previous estimate)**

### 2.1 Foundational web-first roadmap: approximately 78% at the 2026-11-29 snapshot

This uses the current roadmap's qualitative phase assessments and assigns explicit planning weights to the five phases:

| Phase | Current phase estimate | Weight | Weighted contribution |
|---|---:|---:|---:|
| Phase 1 — Backend foundation | 100% | 10% | 10.0 |
| Phase 2 — Developer platform | 100% | 10% | 10.0 |
| Phase 3 — Database, identity and security | 80% | 25% | 20.0 |
| Phase 4 — Core healthcare domain | 65% | 30% | 19.5 |
| Phase 5 — User experience | 75% | 25% | 18.75 |
| **Total** | | **100%** | **78.25% ≈ 78%** |

The phase weights reflect the relative remaining delivery effort, not equal-sized phases. Phases 1 and 2 are complete. Phases 3–5 are still in progress. The 78% figure does **not** mean that the remaining 22% is only polish: important security, patient workflow, IPD and usability work remains.

### 2.2 Full HeapCare target including deferred scope: approximately 58% at the 2026-11-29 snapshot

For the broader target, the additional scope is explicitly included. The workstream weights below make the denominator visible:

| Workstream | Weight | Estimated completion | Contribution |
|---|---:|---:|---:|
| Platform/backend/developer foundation | 15% | 100% | 15.00 |
| Identity, organization, roles and access lifecycle | 15% | 65% | 9.75 |
| OPD/outpatient core: patient, staff, appointments, queue, clinical notes and basic billing | 25% | 68% | 17.00 |
| IPD and broader clinical/finance expansion | 15% | 25% | 3.75 |
| User experience and first-time-user workflow | 10% | 65% | 6.50 |
| Security, QA, accessibility and integrated acceptance | 10% | 55% | 5.50 |
| Production operations, deployment and recovery | 5% | 0% | 0.00 |
| Mobile, OTP and wider ecosystem integrations | 5% | 0% | 0.00 |
| **Total** | **100%** | | **57.50% ≈ 58%** |

This is deliberately lower than the web-first figure because it counts items currently labelled deferred, out of scope or blocked. Those items are not complete merely because they are not part of the current release.

### 2.3 What the percentages do not mean

- They do not indicate production readiness, clinical correctness or regulatory compliance.
- They do not mean that 78% of screens, APIs or test cases are complete.
- They do not replace hospital-owner decisions, qualified clinical review, privacy/legal review, manual accessibility acceptance or load testing.
- A module may have merged backend foundations and still be far from a usable hospital workflow, as IPD demonstrates.

**Status:** these are historical planning estimates, not the current measured completion. The 2026-11-30 status delta above records additional merged work, but the weights and denominator have not yet been formally recalculated. Do not use either figure as a current progress claim until the scope and phase weights are refreshed.

---

## 3. Current implementation snapshot

The current mainline contains the following capabilities.

### 3.1 Platform and developer foundation — strong

- ASP.NET Core / .NET 10 API foundation, middleware, health checks, versioned endpoints and shared observability.
- PostgreSQL and EF Core migrations with model-drift checks, composite tenant/facility relationships, uniqueness and concurrency constraints.
- OIDC/JWT validation and Web Authorization Code + PKCE sign-in.
- Tenant registry and lifecycle, platform-operator separation and initial administrator provisioning.
- Persisted system/custom tenant roles, permission catalogues and server-side authorization.
- Shared typed API client, database operations/backup helpers and a HybridCache package.
- Structured logs, metrics, traces, correlation IDs and local observability stack.

### 3.2 Identity and organization security — M1/M2 complete; M3/M4 partial; M5 gated

- **M1 is complete:** global UserIdentity registry and tenant/platform identity association use the validated OIDC issuer + subject, never email as the unique identity key.
- **M2 is complete for the approved scope:** additive MembershipRoleAssignment persistence/backfill; immutable request assignment context; same-assignment permission/resource-scope evaluation; migration of the approved operational consumers and both control-plane services; independent list/create/scope-update/revoke/expire APIs; append-only before/after assignment history; Web membership/role-assignment UI; and Local real-Keycloak/PostgreSQL acceptance are merged.
- Legacy membership role/scope fields and compatibility endpoints remain. Their retirement and global authorization cutover require a separate parity, migration and rollback release gate.
- **M3 is partially delivered:** invitation persistence/API, invitation administration, real-Keycloak acceptance, provider status/disable/re-enable/session handling and membership/provider lifecycle separation are merged. Outbound email and password-recovery delivery remain NotConfigured / Unsupported until a provider and operational scope are approved.
- **M4 is partially delivered:** the invitation-first People & Access workspace, assignment history, create/resend/revoke flows and Local real-Keycloak acceptance are merged. First TenantAdmin invitation/activation remains blocked pending an approved TenantAdmin permission/delegation model and the system-role assignment split tracked in API #180.
- The current blanket membership.role.assign.system can assign ClinicalUser, which carries encounter signing/amendment authority. Do not grant it to TenantAdmin. No TenantAdmin role or grant has been enabled.
- **M5 remains decision-gated:** the FacilitySite/CareFacility target is documented, but branch/clinic operating ownership, scope inheritance, patient sharing/MRN rules and billing/staff boundaries need hospital-owner approval before schema changes.
- InpatientService remains intentionally fail-closed. Its six dedicated IPD permissions are not granted to any existing role.
- **Patient Chart is partially delivered:** the first read-only OPD visit-history timeline is integrated in the Clinical workspace. It is not a persistent chart hub and does not include demographics expansion, appointments/visits summary, billing ledger, vitals, allergies, prescriptions or diagnostics.

### 3.3 OPD/outpatient domain — usable foundations, not full HIS maturity

- Tenant-owned patient master and hospital registration.
- Hospital-scoped patient name search, duplicate-candidate review and hospital-local MRN policy/assignment.
- Staff/provider profiles with effective-dated hospital/department assignments.
- Date-specific provider availability, appointment booking, cancellation/rescheduling and check-in.
- Walk-in registration, department/day token queue and controlled queue transitions.
- OPD encounter linked to an in-progress queue entry, draft notes, signing, closure and append-only amendments.
- A bounded, summary-only cross-visit OPD history timeline in the Clinical workspace, loaded only after explicit patient identity confirmation and protected by same-assignment `patient.identity.read` + `encounter.read` checks at the API.
- Initial billing service catalogue, visit-linked invoice, partial/full payments, payment history, receipt retrieval and daily collection.
- Local Keycloak/PostgreSQL browser and API workflows for important OPD paths, including the Patient Chart visit-history slice.

### 3.4 IPD — technical API base only

Implemented: persistence, guarded admission creation from an existing same-hospital registration, paginated/detail reads, first-bed assignment, same-hospital transfer, placement history, concurrency protection, audit attribution and tenant/hospital/department isolation.

Not implemented/approved: cancellation, discharge, bed reservation/readiness/housekeeping, override rules, six-role positive access matrix, enabled IPD roles, full Web workspace and hospital-approved admission-to-discharge procedure. Existing roles are denied access intentionally.

### 3.5 Web UX — improving, but not first-time-user complete

Recent merged usability increments:
- Provider name and designation appear in availability-session selection and rescheduling.
- Reception offers a permission-gated “Book appointment with selected patient” hand-off to Appointments.
- Queue, Billing and Appointment Management auto-load when a valid authorized Department/date context exists; the app does not guess a department in multi-department hospitals.
- Hospital Overview contains a permission-aware setup checklist for department structure, MRN policy, staff assignments, billing catalogue and team access.
- Shared prerequisite explanations appear beside disabled actions in Booking, Appointment Management, Billing, Queue, Patient Registration, Staff assignment and Clinical queue/signing.
- Billing print output isolates the selected invoice/receipt. Cross-visit print isolation and multi-page A4 PDF output passed exact-head Web CI in PR #133.
- Switching billing visits clears unsent payment amounts/references and service quantities.

These changes reduce avoidable clicks and close several cashier workflow defects. They do not replace a persistent Patient Chart, patient-wise billing ledger, moderated usability study or manual accessibility acceptance.

---

## 4. First-time-user usability assessment

### Verdict: a new hospital user will still need training

The product has coherent backend boundaries, but the user journey remains distributed across workspaces. A front-desk operator should think in terms of a patient and the task to complete—not in terms of API modules, queue entities, identity memberships and permission codes.

### 4.1 Confirmed product gaps

| Gap | Current behavior | What a scalable hospital product needs |
|---|---|---|
| Patient Chart Hub is incomplete | The Clinical workspace now shows a bounded summary-only OPD visit-history timeline after explicit identity confirmation. Reception still does not open a persistent patient chart, and permission-separated Summary, Appointments & Visits and Billing & Ledger sections are not implemented. | One patient record with independently authorized Summary, Clinical History, Appointments & Visits and Billing & Ledger sections. |
| Billing has no patient ledger | Billing loads eligible visits by Department/date and selects a token; identity is intentionally hidden. | Authorized patient/MRN lookup, invoice history, dues, filters and ledger across visits. |
| Invoice/receipt documents | Dedicated invoice and receipt print views are implemented; automated print-media isolation, cross-visit separation and multi-page A4 output pass Web CI. | Complete local/visual review and hospital-specific document/legal configuration; statutory tax treatment remains separate and unapproved. |
| Billing corrections are absent | Issued invoice line snapshots and payment entries are immutable; no credit note/refund/waiver workflow exists. | Audited adjustments, concessions, void/credit note and refund/reversal events with approvals. |
| Patient history is partially connected | A bounded summary-only timeline lists prior OPD visit metadata after identity confirmation; note/amendment text and other clinical data remain excluded. Date-range filters and a persistent chart hub are not implemented. | Longitudinal history with strict role-based access, date/department navigation and clinician identity confirmation. |
| Clinical data is largely free text | OPD has five note sections and append-only amendments. | Governed structured observations/vitals, allergies, medicines, prescriptions and investigations—introduced only after clinical approval. |
| Appointment searching is partially complete | The UI supports a selected Department, inclusive date range (maximum 31 days), status and assigned-provider filters. Appointment rows still show shortened patient/provider identifiers; patient/MRN search and permission-aware patient identity presentation are not implemented. | Add authorized patient/MRN search and display only minimum-necessary patient/provider identity under explicit permissions, while retaining bounded date/status/provider filters and hospital/department scope. |
| First-time setup is fragmented | Hospital Overview now provides a permission-aware checklist for core configuration, but setup still spans separate modules and requires administrator guidance. | Complete guided onboarding with role-specific steps and moderated first-time-user validation. |
| Team onboarding is fragmented | Invitation-first People & Access and scoped role assignment history are implemented; first TenantAdmin onboarding remains gated by permission governance. | Complete first-admin invitation/activation after the approved TenantAdmin policy and system-role assignment split. |
| Department defaults are inconsistent | Shared context helps, and Queue/Appointments/Billing now auto-load when valid. Multi-department hospitals still need explicit selection in some workspaces. | Remember last valid Department per user/hospital; never guess when multiple choices exist. |
| Disabled-action guidance is inconsistent | Some prerequisites are explained, but not every disabled action explains why and how to proceed. | A consistent explanation beside each blocked primary action. |
| Setup overview is partial | A permission-aware setup checklist is present, but it is not a full onboarding wizard or operational readiness certification. | Expand only after moderated hospital-user research and approved role-specific setup requirements. |

### 4.2 Deliberate privacy controls that must not be removed

- Queue DTOs intentionally expose operational tokens rather than patient identity.
- Clinical users retrieve the hospital-scoped patient identity after opening an encounter and explicitly confirm it before viewing or editing clinical notes.
- Patient identity must not be exposed to Billing, Reception, Queue or other roles simply because a related record can be read.
- Patient chart tabs must have independent permissions: access to billing does not imply access to clinical notes, and access to clinical notes does not imply billing authority.
- Signed notes remain immutable; corrections remain append-only amendments.
- Issued invoices and recorded payments remain immutable; corrections must use auditable financial events.

The solution is a properly permissioned Patient Chart and contextual identity presentation—not removing the existing isolation safeguards.

### 4.3 Additional architecture and scale gaps

1. **FacilitySite model:** Tenant supports multiple Hospitals, but branch/campus/clinic is not yet a first-class site. Role scopes are Tenant/Hospital/Department, with no accepted site inheritance model.
2. **Patient identity across sites:** MRN uniqueness, duplicate discovery and clinical record sharing across hospitals/sites remain undecided. Cross-tenant sharing stays denied.
3. **Staff identity boundary:** Staff profiles are separate from login identities and memberships. Account linking, credential validation and clinical privileging need distinct governed workflows.
4. **Scheduling maturity:** availability is explicit date-specific sessions; recurring schedules, holidays, leave, waitlists and reminders are not part of the current scheduling baseline.
5. **Application maintainability:** ClinicalWorkspace and the Development-only PlatformOnboarding workflow were extracted from `src/app/App.tsx` into `src/features/clinical/ClinicalWorkspace.tsx` (#152) and `src/features/platform/PlatformOnboarding.tsx` (#153), with exact-head Web CI passing. The top-level `Workspace` orchestration and state for other modules still remain centralized; continue incremental feature/route extraction after preserving behavior and real-Keycloak acceptance. Do not perform a wholesale rewrite.
6. **Operational scale:** CI verifies key concurrency and database invariants, but representative multi-hospital load/performance testing, production observability, provider-native recovery and operational drills remain.
7. **Human acceptance:** no moderated first-time-user test with real front desk, cashier, doctor and hospital administrator roles has been recorded as completed.

---

## 5. Open issue register as of 2026-11-30

All 11 HeapCare repositories were checked on 2026-11-30. **Zero pull requests are open** following the merge of Web #152, Local #63 and Doc #260. The remaining 16 open issues are product, security, clinical, accessibility or explicitly deferred work:

| Repository | Issue | Current status / purpose |
|---|---:|---|
| HeapCare.Doc | #228 | Parent identity/organization redesign epic; M1/M2 complete for approved scope; M3/M4 partial; M5 gated; invitation/assignment and Local integrated acceptance merged; TenantAdmin and FacilitySite decisions remain gated. |
| HeapCare.Api | #160 | M3 invitation/provider lifecycle follow-up; core invitation/provider status flows merged, outbound delivery/password recovery remain NotConfigured. |
| HeapCare.Web | #110 | M4 user administration; invitation-first People & Access, assignment history and lazy loading merged; role-assignment UI is aligned to the Local fixture; first TenantAdmin invite/activation and approved delegation flow remain. |
| HeapCare.Api | #180 | Security gate to split non-clinical and clinical system-role assignment authority before TenantAdmin can be enabled. |
| HeapCare.Doc | #198 | FacilitySite / branch / campus / clinic ownership, scope inheritance, patient-sharing, MRN and finance decisions pending. |
| HeapCare.Doc | #200 | IPD policy and admission-to-discharge workflow; current API foundation remains ungranted and Web workflow is absent. |
| HeapCare.Doc | #201 | Manual WCAG 2.2 AA acceptance for six roles across OS/browser/screen-reader combinations. |
| HeapCare.Doc | #254 | Decision-only gate for patient identity visibility and patient-wise billing ledger access. |
| HeapCare.Doc | #245 | Doctor identity, credentials, clinical privileges and e-prescribing product/clinical epic; not implemented. |
| HeapCare.Api | #179 | API implementation for clinician identity linkage, privileges and e-prescribing; approval-gated. |
| HeapCare.Web | #121 | Doctor dashboard, Patient Chart and e-prescription workspace; depends on approved clinical/API contracts. |
| HeapCare.Local | #57 | Integrated doctor/privilege/prescription acceptance; depends on approved clinical workflow and implementation. |
| HeapCare.Doc | #197 | Production identity, hosting, security, provider-native backups and recovery; explicitly deferred until local product completion. |
| HeapCare.Site | #9 | Domain purchase and public-site deployment; explicitly deferred. |
| HeapCare.Mobile | #2 | OTP service security approval; blocked pending credential rotation, threat model, provider, KMS, abuse controls and privacy decisions. |
| HeapCare.Mobile | #3 | Mobile/OTP planning; deferred until the web release and OTP security gates are complete. |

Closed issues such as API #159 and Local #51 are no longer listed as open blockers. Do not infer that an open parent epic means every child implementation item is still outstanding; use the current roadmap and exact issue acceptance criteria.

---

## 6. Roadmap to 100% — dependency-ordered delivery

This roadmap makes current “out of scope” items visible as later work packages. They are not silently counted as done. Completion means each approved requirement has implementation, automated tests, integrated acceptance, documentation and an owner-approved outcome.

### Wave 0 — Freeze the target and decisions

**Goal:** avoid building features on unresolved hospital policy.

- Define the initial customer profiles: one-hospital independent hospital, multi-hospital organization, branch/campus network and standalone clinic.
- Define the first pilot workflows and the roles that execute each task.
- Confirm the web-first MVP boundary versus the broader 100% roadmap.
- Maintain an explicit decision register for patient identity, finance/tax, clinical documentation, IPD, site structure and privacy.
- Validate each role's permission matrix with hospital owners; do not treat existing defaults as product-owner approval.

**Exit:** a signed product scope, user-role matrix and pilot acceptance checklist.

### Wave 1 — Finish identity, membership and onboarding security (M2–M4)

**Repositories:** HeapCare.Api, HeapCare.Web, HeapCare.Local, HeapCare.Doc.

1. Complete M2 independent role-assignment API contracts:
   - List assignments for one membership with each role's own permissions and scopes.
   - Add a new assignment without replacing other assignments.
   - Update only that assignment's scopes.
   - Revoke/expire one assignment without deactivating the entire membership.
   - Activate/deactivate with explicit actor, reason, effective dates and audit.
   - Keep last-active-admin and self-lockout safeguards.
   - Preserve the exact effective access of existing users during cutover.
2. Complete operation-level permission/scope parity, non-HTTP consumer inventory and before/after outcome tests.
3. Complete Local real-Keycloak acceptance for multiple independent assignments, cross-hospital and cross-department denial, role delegation and suspended/deactivated lifecycle.
4. Design and implement TenantAdmin as organization administration only; it must not imply patient or clinical access.
5. Deliver M3 provider-neutral invitations and lifecycle:
   - Pending, accepted, expired and revoked invitation states.
   - Verified issuer + subject binding at acceptance; email is delivery metadata only.
   - Single-use acceptance, expiry, revoke and safe resend/recovery.
   - Provider enable/disable and session revocation only where provider capability is confirmed.
   - Idempotent provider calls, reconciliation of partial failures and metadata-only audit.
6. Deliver M4 tenant user directory and guided onboarding:
   - PlatformOperator tenant creation and first TenantAdmin invitation.
   - TenantAdmin organization/user administration.
   - HospitalAdmin delegated assignments.
   - Explain role, permission and scope in plain language.
   - Do not merge staff profile, employment record, OIDC identity and membership into one entity.

**Exit:** all role/assignment lifecycle and invitation scenarios pass PostgreSQL and real-Keycloak tests; access parity is demonstrated; Web role journeys are complete.

### Wave 2 — Complete multi-hospital, branch and clinic architecture (M5)

**Repositories:** HeapCare.Api, HeapCare.Web, HeapCare.Local, HeapCare.Doc.

- Accept ADR-019 decisions before schema or permission changes.
- Define branch/campus/site versus hospital versus clinic versus department.
- Define whether a clinic is a FacilitySite or a service/department within a Hospital.
- Define site-scoped and parent organization-scoped roles with no implicit privilege inheritance.
- Define staff coverage and assignments across sites.
- Define patient discovery, MRN uniqueness, duplicate review and record visibility across sites.
- Backfill each existing Hospital to the accepted site model without destructive changes.
- Update facilities, patient, appointment, queue, OPD, billing and audit modules incrementally.
- Test sibling-site and cross-tenant denial plus representative one-hospital, multi-hospital, branch and clinic scenarios.

**Exit:** all representative organization structures pass PostgreSQL migration rehearsal and Local real-Keycloak acceptance.

### Wave 3 — Patient-first OPD experience and Patient Chart

**Repositories:** HeapCare.Api, HeapCare.Web, HeapCare.Doc.

- **Delivered first slice:** a bounded, read-only, summary-only OPD encounter-history timeline with Department scoping, stable newest-first paging, amendment-presence metadata and no note text. It is rendered after explicit patient identity confirmation. API #183, Web #151 and Local #63 are merged; integrated acceptance evidence is recorded in `qa/patient-chart-visit-history-acceptance-2026-11-30.md`.
- **Still required:** build a persistent Patient Chart Hub from authorized patient search/selection; add independently permissioned Summary, Appointments & Visits and Billing & Ledger sections; add navigation from Reception/appointments/queue/MRN contexts; add date filters and further chart modules only after their own data, privacy and clinical authorization decisions.
- Keep section permissions separate and retain clinical identity confirmation.
- Add patient demographics such as phone/gender only after purpose, data minimization, verification, privacy, retention and access decisions.
- Add structured vitals/observations with units, time, author, provenance, validation and correction history.
- Add allergy/intolerance records and reconciliation/verification lifecycle.
- Later add prescription and investigation/order summaries only after clinical catalogue, authoring, signing, cancellation, fulfilment and result-visibility policy is approved.

**Exit:** a clinician can understand a patient's authorized longitudinal history without exposing notes to reception/billing users, and all six-role positive/negative access tests pass.

### Wave 4 — Mature OPD scheduling, queue and finance

**Appointments and scheduling**
- Add patient/MRN/provider/date-range/status search.
- Replace shortened IDs with permission-aware display names.
- Define recurring templates, holidays, provider leave, clinic hours, waitlist and reminders as approved requirements.
- Make rescheduling history, no-show and check-in recovery understandable.
- Add hospital-local timezone and operational schedule guidance.

**Queue and reception**
- Introduce role-appropriate patient identity on authorized operational surfaces while preserving token-only queue views where identity is not permitted.
- Add clear no-provider/no-schedule/invalid-prerequisite guidance.
- Add patient-first quick actions for booking, walk-in and visit follow-up.
- Add first-time hospital setup checklist and consistent disabled-action hints.
- Test high-volume queue behavior and concurrent token allocation.

**Billing and finance**
- Patient-wise billing ledger/search by MRN, name, invoice number, date range, status and outstanding balance.
- Permission-aware identity on billable visits, invoices and receipts.
- Printable/downloadable itemized invoice before payment and separate payment receipt after payment.
- Hospital document configuration: legal details, numbering, logo, tax applicability and currency.
- Auditable debit/credit notes, discounts/concessions, voids and refunds/reversals.
- Deposits/advances, cashier shift/close reconciliation, ageing and richer finance reports.
- Statutory GST/tax and legal invoice review before claiming compliant tax invoices.
- Later integrate payment gateway and accounting only after reconciliation ownership and failure handling are designed.

**Exit:** front desk and cashier can complete appointment/walk-in, check-in, visit billing, payment, print and patient-ledger recovery without manual database or API knowledge.

### Wave 5 — Complete IPD ADT and bed management

**Repositories:** HeapCare.Api, HeapCare.Web, HeapCare.Local, HeapCare.Doc.

1. Obtain hospital-owner decisions: admission-before-bed, mandatory data, admission/cancellation eligibility, reason codes and discharge authorization.
2. Decide occupancy versus reservations, bed blocks, housekeeping/readiness, transfers and overrides.
3. Approve the six-role capability and scope matrix for read/admit/assign/transfer/cancel/discharge.
4. Implement cancellation and discharge services/routes with transactional history, actor/reason and audit.
5. Build the Web IPD workspace: admissions, bed board, placement/transfer history, cancellation and discharge.
6. Complete concurrency, double-booking, site and negative authorization testing.
7. Only then consider IPD billing hand-off and further clinical modules.

**Exit:** an approved hospital can admit, place, transfer, cancel and discharge through a role-authorized user journey with complete audit history.

### Wave 6 — Advanced clinical and hospital operations modules

These were intentionally outside the initial IPD/OPD slices and must become separate product/clinical decisions rather than placeholder fields.

- Nursing notes and handover.
- Structured observations/vitals and escalation workflow.
- Medication orders and Medication Administration Record (MAR).
- Pharmacy and medication inventory.
- Laboratory and diagnostics orders/results; LIS/RIS/PACS integration.
- Clinical discharge summaries, referrals and procedures.
- Emergency/triage/ICU/theatre workflows if the target hospitals require them.
- Inventory, procurement and stock management.
- HR/payroll and workforce operations.
- Patient portal and patient-facing services.

Each module requires clinical owner, role matrix, data retention, audit, interoperability, failure/reconciliation and workflow acceptance before implementation.

### Wave 7 — Enterprise integrations and patient communication

Currently deferred/out of the initial release:

- ABDM/ABHA and other approved interoperability.
- TPA/insurance and payer workflows.
- External payment gateway, accounting and reconciliation.
- SMS/email/WhatsApp notifications, appointment reminders and delivery tracking.
- Patient portal, self-service booking and reports.
- Document storage, upload and secure report access.

These should be prioritized against pilot-hospital needs and approved legal/security requirements; do not build integrations just to increase feature count.

### Wave 8 — Security, performance, accessibility and operational acceptance

Run throughout delivery, with a formal final release gate:

- Complete M6 migration, rollback, fresh-install and populated-upgrade acceptance.
- Full API permission/scope matrix, audit success/denial/rollback and non-HTTP consumer verification.
- Qualified threat review and independent penetration test; resolve critical/high findings.
- Manual WCAG 2.2 AA acceptance for six roles across the OS/browser/assistive-technology matrix in issue #201. Automated CI is regression evidence, not conformance sign-off.
- Moderated usability sessions with front desk, cashier, doctor, nursing, facility manager and hospital administrator personas.
- Representative load and concurrency tests: large tenants, multi-hospital users, queue peaks, appointments, billing and audit.
- Observability SLOs, alerting, support/admin access review, data retention/deletion and incident-response exercises.
- Validate cache invalidation, database indexes, pagination, background work and graceful provider outages as those capabilities are introduced.

**Exit:** no unresolved critical/high security or data-integrity issues; agreed performance and accessibility goals pass; hospital workflows are accepted by qualified users.

### Wave 9 — Production deployment, recovery and support

**Currently deferred under HeapCare.Doc #197 and HeapCare.Site #9.**

- Select hosting provider, region, data residency and operational owner.
- Select production OIDC issuer and maintain subject/identity continuity.
- Domain, DNS, TLS, ingress, WAF, CORS, CSP and email-delivery configuration.
- Production PostgreSQL TLS, encryption, secret custody and rotation.
- Encrypted off-site backup, WAL/PITR, retention, RPO/RTO and provider-native restore drills.
- Deployment pipeline, environment promotion, migration approvals, rollback and release controls.
- Monitoring, alerting, SLOs, incident response, on-call ownership and customer support process.
- Legal/privacy/security review and hospital data-processing agreements before real patient data.

Local Docker, CI logical backup/restore and hosted tests are not evidence of provider-native disaster recovery or production readiness.

### Wave 10 — Mobile and OTP (deferred/blocked)

**HeapCare.Mobile #2/#3 and HeapCare.OtpService.**

- Revoke/rotate the historical SMTP credential and complete a fresh threat model first.
- Approve provider adapter, TTL, resend/attempt limits, distributed rate limits and abuse controls.
- Approve KMS/HSM envelope encryption, keyed lookup, key rotation, tenant/patient/contact binding, audit and retention.
- Only then implement OTP service and security tests.
- Decide mobile scope/platforms and authentication journeys after the web version is complete.
- Never store/log OTP plaintext or treat successful message delivery as identity verification.

### Low-priority platform portfolio view

A separately permissioned, read-only view for the designated HeapCare platform owner to list Tenant and Hospital/site metadata is documented as low priority. It must not expose patient/clinical information, staff personal data, tenant write actions or impersonation, and must not be hardcoded to a person's email or OIDC subject.

---

## 7. Recommended immediate execution order

1. **Finish M2 lifecycle and Local authorization acceptance** before declaring the identity redesign complete.
2. Start M3 invitations/provider-neutral lifecycle only after the role-assignment API contract is stable.
3. Deliver M4 tenant user directory and guided onboarding after M2/M3 API contracts.
4. Resolve ADR-019 / site scope before enabling a branch/clinic customer model.
5. Start the Patient Chart and patient billing ledger as the next high-value user-facing vertical slice.
6. Complete invoice/receipt documents and auditable finance correction workflows.
7. Obtain hospital IPD policy and complete the ADT/bed workflow without enabling permissions prematurely.
8. Finish manual accessibility and moderated usability acceptance in parallel with UX changes.
9. Freeze core web scope, then reopen production deployment, OTP/mobile and integrations as explicit release programmes.

**Do not parallelize work that depends on unresolved authorization, site, clinical or finance decisions.** API contract, UI and Local acceptance may proceed in parallel only after their shared boundary is stable.

---

## 8. Explicit definition of 100% completion

HeapCare should be called 100% complete for the agreed target only when:

- The agreed hospital customer profiles and user-role workflows are delivered.
- Identity, multiple role assignments, invitations and site scopes are fully implemented, audited and accepted.
- Patient-first OPD, longitudinal chart, appointments, queue, complete agreed billing and the approved IPD workflow work end-to-end.
- All explicitly selected extended modules/integrations have approved scope and acceptance evidence; deferred modules are either delivered or formally removed from the target by product decision.
- Data migration, rollback, access parity, security, audit and tenant isolation pass.
- Manual accessibility and usability acceptance is signed off.
- Performance, backup/restore, disaster recovery, deployment, observability and support operations are accepted.
- Production and mobile/OTP decisions have either been delivered or explicitly excluded from the agreed release target.

A 100% software checklist is not a claim of regulatory compliance or clinical safety certification. Those require separate qualified reviews and hospital approvals.

---

## 9. Repository baseline and recent evidence

### Mainline refs checked

| Repository | Current main HEAD | Latest relevant merged work |
|---|---|---|
| HeapCare.Api | `ae5ff67538c18004eb1b5fc2663f93f75818897a` | Assignment-aware role/membership administration (#172/#173) and provider details (#174) |
| HeapCare.Web | `a636a71301ef5a997554c727a89d37668ab512fe` | Reception handoff, provider display, Queue/Billing/Appointments auto-load (#113–#117) |
| HeapCare.Doc | `f413f354b23b0244f689d82077d277cc2a96d54e` | QA review and M2 roadmap updates |
| HeapCare.Local | `111f933f624c8dc0c60b86f18b4f532e2515a53c` | Real-Keycloak identity and multi-tenant acceptance foundation |

Zero pull requests are open across the 11 HeapCare repositories after Web #152, Local #63 and Doc #260 merged on 2026-11-30. All required CI for these increments passed.

### Recent merged increments

- API #172 — TenantRoleAdministrationService moved to same-assignment permission/scope and complete-set delegation checks; exact-head Release, 23/23 unit, 287/287 PostgreSQL integration, Docker and migration rehearsal passed.
- API #173 — TenantMembershipAdministrationService moved to assignment-aware checks; exact rebased-head Release, 23/23 unit, 288/288 PostgreSQL integration, Docker and migration rehearsal passed.
- API #174 — availability sessions now return provider name and designation; exact-head Release, 23/23 unit, 288/288 PostgreSQL integration, Docker and migration rehearsal passed.
- Web #113 — provider name/designation in booking and rescheduling selectors; 142/142 unit tests, Chromium E2E, Firefox/WebKit, Docker/CSP passed.
- Web #114 — direct Reception-to-booking handoff; 143/143 unit tests, Chromium and Docker E2E, Firefox/WebKit, Docker/CSP passed.
- Web #115 — Queue auto-load; 145/145 unit tests, Chromium and Docker E2E, Firefox/WebKit, Docker/CSP passed.
- Web #116 — Billing auto-load with safe Department behavior; 148/148 unit tests, Chromium and Docker E2E, Firefox/WebKit, Docker/CSP passed.
- Web #117 — Appointment list auto-load and filter refresh; 148/148 unit tests, Chromium and Docker E2E, Firefox/WebKit, Docker/CSP passed.

These are exact-head automated test results, not manual hospital-user or production acceptance.

### Principal source documents

- [Product roadmap](roadmap.md)
- [User-management redesign execution plan](../engineering/user-management-redesign-plan.md)
- [Assignment-aware consumer migration plan](../engineering/assignment-aware-consumer-migration-plan.md)
- [Usability and functional-gap review](../engineering/usability-functional-gap-review-2026-11-29.md)
- [OPD module contract](https://github.com/HeapCare/HeapCare.Api/blob/main/docs/modules/opd/README.md)
- [Billing module contract](https://github.com/HeapCare/HeapCare.Api/blob/main/docs/modules/billing/README.md)
- [Appointments module contract](https://github.com/HeapCare/HeapCare.Api/blob/main/docs/modules/appointments/README.md)
- [IPD module contract](https://github.com/HeapCare/HeapCare.Api/blob/main/docs/modules/inpatient/README.md)

This report is a planning and source-review baseline dated 2026-11-29. Update the scores only when scope, acceptance evidence or delivered capability changes; do not increase them solely because a PR merged.

## Delivery update — 2026-11-29 (M2/M3)

**Merged:**
- M2 independent membership role-assignment lifecycle and assignment-aware authorization/control-plane migration.
- M3 secure tenant invitation API, EF migration `20261129173901_AddTenantInvitations`, role/scope snapshots, one-time hashed secrets, verified-email + OIDC subject acceptance, resend/revoke/expire lifecycle, rate limiting and append-only audit.
- Local real-Keycloak acceptance against API `main`, including multi-role invitations with separate Hospital/Department scopes, single-use redemption, browser PKCE and six-role accessibility baseline.

**Web administration:** Tenant invitation management is implemented in HeapCare.Web PR #119. It has passed unit tests, production build, browser E2E, Firefox/WebKit accessibility checks and Docker smoke verification; merge remains pending.

**Still not complete:** production invitation email delivery/outbox and retry/bounce handling; remaining provider account recovery/session-revocation lifecycle; platform onboarding/user-directory polish; FacilitySite/branch/clinic decisions; IPD clinical permission/workflow approval; production identity-provider and deployment readiness. IPD permissions remain non-assignable and fail-closed.

M3 should be reported as **partially delivered**, not 100% complete, until production delivery and provider lifecycle controls are implemented and verified.

## Follow-up scope addition — 2026-11-30: doctor identity and e-prescribing

A focused clinical workstream has been added to the full HeapCare target. The current ClinicalUser role and OPD encounter draft/sign/amend foundation do **not** constitute a verified doctor account or an operational e-prescribing workflow.

New tracked product work:
- [HeapCare.Doc #245](https://github.com/HeapCare/HeapCare.Doc/issues/245) — product/clinical epic for doctor identity, credential and hospital-specific privilege, Patient Chart, diagnosis, e-prescription lifecycle and pharmacy hand-off.
- [HeapCare.Api #179](https://github.com/HeapCare/HeapCare.Api/issues/179) — identity/profile linkage, privilege checks, prescription API, immutable signing/correction, audit and pharmacy hand-off contract.
- [HeapCare.Web #121](https://github.com/HeapCare/HeapCare.Web/issues/121) — doctor dashboard, Patient Chart, consultation and prescription authoring/review/sign.
- [HeapCare.Local #57](https://github.com/HeapCare/HeapCare.Local/issues/57) — real-Keycloak/PostgreSQL/browser end-to-end acceptance and negative authorization.

The scope is reflected in [Product Blueprint v1](blueprint-v1.md), [the doctor workflow specification](workflows/doctor-login-consultation-and-prescribing.md), [ADR-021](../architecture/decisions/ADR-021-doctor-identity-clinical-privileges-and-prescriptions.md), [the module catalogue](module-catalogue.md) and [the visual HTML addendum](doctor-clinical-workflow-addendum.html).

This addition does not change the historic 2026-11-29 completion estimates. It makes the target denominator more explicit. Existing roles remain fail-closed for prescribing until the clinical responsibility matrix, privilege policy and positive/negative tests are accepted. Prescribing, pharmacist dispensing and nursing medication administration remain separate workflows. No clinical, legal, privacy or production approval is implied.
