# HeapCare Usability and Functional-Gap Review

**Review date:** 2026-11-29  
**Review basis:** Current `main` source in HeapCare.Api and HeapCare.Web. This is a source-code review, not a completed hospital-user usability study.  
**Overall verdict:** The submitted QA assessment is substantially correct. The corrections and qualifications below distinguish missing capabilities from features that already exist, and separate quick UX improvements from data-model and clinical/financial workflow work.

## 1. Executive assessment

HeapCare has a solid foundation for tenant isolation, scoped authorization, auditability and workflow integrity. The next product risk is not primarily backend layering: it is that a hospital operator has to understand separate technical workspaces to complete one patient journey.

A patient journey currently spans patient search/registration, appointment booking, queue handling, clinical encounter and billing. Selected-patient state is held in the Web application's React state and is cleared when tenant/hospital context changes; there is no persistent longitudinal Patient Chart Hub. Some operational tables deliberately show tokens or opaque IDs rather than patient identity, while the Clinical workspace verifies patient identity after opening an encounter.

The requested improvements are valid, but a number of them require new API contracts, authorization decisions and domain models. One appointment finding needs correction: booking is already available under Appointments alongside schedule management; the remaining usability issue is discoverability and the navigation handoff from Reception. The larger gaps must not be treated as only a CSS or component redesign.

## 2. Findings by area

### 2.1 Patient billing, ledger, invoice and receipt

**Confirmed gaps**
- The current Billing API exposes service-catalogue operations, invoice creation, invoice by visit, invoice by ID, payment history, payment recording, receipt by payment and daily collection reporting. There is no patient-wise invoice/ledger search endpoint.
- The Billing workspace loads visits using one Department and one business date. The visit selector shows token number and status, and the UI explicitly says patient identity is not exposed in that selector.
- The invoice and receipt DTOs contain `PatientId`, but do not carry patient name, MRN, phone, age/gender or hospital display details. The queue DTO does not include PatientId or patient display fields.
- The only print action is on a payment receipt. The print stylesheet hides all page content except `.billing-receipt`; the invoice itself has no print or PDF action. An unpaid invoice can be viewed on screen, but there is no way to print that itemized invoice from the current UI.
- Invoice statuses are currently `Issued`, `PartiallyPaid` and `Paid`. There are no invoice-line amendment, discount/concession, void, refund or credit-note operations in the current Billing contracts/endpoints.
- The current receipt DTO contains receipt number, invoice number, hospital ID, patient ID, payment amount/method/reference and timestamp. It does not contain cumulative paid amount or remaining balance.

**Important corrections / data constraints**
- Reception already supports patient search by name and, for suitably authorized users, exact MRN lookup. Patient search exists; patient-level billing search and a unified Patient Chart do not.
- Patient registration and PatientDto currently contain given/middle/family name and optional date of birth. Phone, gender and contact-verification fields are not part of this contract. Phone-based search and a patient document showing gender cannot be implemented accurately until those data fields, their validation and privacy policy are designed.
- Patient identity must not be disclosed merely because a user can read an invoice. Billing identity enrichment should use the approved least-privilege patient identity permission and hospital/department scope checks.

**Backlog**
1. Patient Billing & Ledger query: MRN, patient name, invoice number, date range, status, department and outstanding balance; include pagination and tenant/hospital scope predicates.
2. Show patient name and MRN on billable visit, invoice and receipt surfaces only when the caller has the required patient-identity permission and scope. Keep a safe token/reference-only fallback.
3. Create a printable itemized invoice document independently of payment. Provide print and downloadable PDF output only after hospital-specific legal header/tax configuration is available.
4. Create a separate payment receipt template with payment-level details and current balance information. Support A4/A5 and 80mm layouts only after a consistent print/PDF rendering decision.
5. Design post-issue financial corrections as auditable financial events: additional invoice/debit note, concession/discount approval, void/credit note, payment reversal/refund and reason/actor tracking. Do not silently mutate an issued invoice or delete a payment.
6. Define hospital invoice configuration: legal name/address/contact, registration/tax identifiers, logo, currency, tax applicability, rounding, document numbering and amount-in-words rules. Do not assume every hospital is GST-registered or every service has the same tax treatment.

### 2.2 Patient chart and longitudinal clinical history

**Confirmed gaps**
- The Web application has no Patient Profile/Chart route. Reception selection stores one selected Patient object in component state and supports booking/walk-in actions; it is not a persistent chart.
- The Patient API supports demographic registration, name search, single-patient lookup, department-scoped patient lookup and MRN operations. It does not expose a patient-level history timeline.
- The Clinical workspace loads queue entries for a selected department and one queue date. It opens an encounter by queue-entry ID or an already-known encounter ID. There is no API to list a patient's encounters across dates/departments.
- The OPD encounter model currently has ChiefComplaint, History, Examination, Assessment and Plan text fields, plus append-only amendments. It has no structured vitals, allergy, prescription, medication-order, investigation-order or lab-result model.

**Existing safeguard to preserve**
- The Clinical queue deliberately displays operational tokens rather than patient identity. After an authorized user opens the encounter, the workspace loads the hospital/department-scoped patient record and requires the clinician to confirm identity before viewing or editing the note. The Patient Chart should improve continuity without removing this identity-confirmation safeguard.

**Backlog**
1. Add a hospital-scoped Patient Chart Hub accessible from Reception search, appointment/queue records, clinical encounters and MRN references.
2. Provide Summary, Clinical History, Appointments & Visits, and Billing & Ledger sections. Each section must use its own permission and resource-scope checks; having access to one section must not silently grant access to all others.
3. Add a patient encounter-history query with pagination, department/date filters and signed/amended status metadata. Do not expose notes to reception or billing roles by default.
4. Model vitals as structured observations with value, unit, measured time, author and provenance. Define validation and correction history.
5. Add allergy/intolerance records with status, reaction, severity, verification state, author and reconciliation timestamps.
6. Add prescription and investigation/order summaries only after medication catalogue, prescribing authority, signing, cancellation, fulfilment and result-visibility rules are approved.
7. Do not store phone, gender or other patient demographics until collection purpose, validation, retention and access policy are agreed.

### 2.3 Appointments

**Current implementation and remaining gaps — verified 2026-11-30**
- Reception provides a permission-gated “Book appointment with selected patient” action. It navigates to the existing booking workspace and preserves the selected Patient in shared App state. A direct quick-book action on the future Patient Chart is not implemented.
- The booking and reschedule session selectors display provider name and designation alongside session times.
- Appointment list remains Department + one local date + status + pagination. Patient-name/MRN, provider and date-range search are not implemented.
- Appointment list rows still display truncated internal Patient/Provider references rather than readable names; identity visibility needs its own role/scope decision.
- The booking flow still requires patient, Department, date, session and slot selection, but now explains missing prerequisites before availability search.

**Remaining backlog**
1. Add Patient Chart quick-book actions when the chart and its authorization contract are implemented.
2. Patient-name/MRN appointment search and patient-wise ledger lookup remain gated by HeapCare.Doc #254. Bounded date-range and optional provider appointment filters are delivered via API #181/Web #147; Local PR #61 real-Keycloak acceptance passed. Web #149 separately ensures the provider filter follows existing staff.read access, while availability publishing stays under availability.manage. Do not add patient search until #254 is approved.
3. Provide a patient-facing next-appointment lookup through the Patient Chart rather than making staff infer this from a Department/date list.

### 2.4 Overall usability and mental model

**Confirmed / partly confirmed**
- The primary navigation separates Reception, Patient Registration, Appointments, Staff, Queue, Billing, Facilities, Memberships and Roles & Permissions. Keycloak identity, tenant membership and clinical Staff are separate domain concepts and screens.
- Appointment Management, Queue and Billing automatically load their lists when active and a valid API-authorized Department/date context exists. Manual refresh remains available. Clinical Queue still has an explicit refresh action.
- The shared App remembers the last Department in tab-scoped session storage, scoped by OIDC issuer/subject + Tenant + Hospital. It restores only a Department still present in the current API-filtered list; a multi-Department hospital has no arbitrary fallback.
- Hospital Overview has a permission-aware setup checklist for Department structure, MRN policy, aggregate staff assignments, billing service catalogue and manageable team membership. It distinguishes Configured, Review, Setup needed and Not verified; the checklist does not certify clinical, finance or production readiness.
- HeapCare.Web PR #129 is merged as `c271f3e0e7f1addecc77fd5ee46173523803c0fc`. It adds a shared prerequisite hint to Booking, Appointment Management, Billing, Queue, Patient Registration, Staff assignment and Clinical signing/queue actions. Exact-head CI #46357190565 passed 180 tests, production build, Chromium E2E, OIDC suite discovery, Docker/CSP and Firefox/WebKit smoke. The hints distinguish loading from genuinely missing configuration and are linked to disabled actions with `aria-describedby`.

**Remaining backlog**
1. Patient-first workflow: select/register patient once, then offer additional actions such as View Bill and Collect Payment according to permissions. Existing Reception booking, Queue walk-in and Clinical workflows remain separately permission-gated; do not imply a unified Patient Chart exists.
2. Validate the contextual hints from Web PR #129 with moderated front-desk, billing and clinical users; extend coverage only where the review finds another disabled action with an actionable prerequisite.
3. Complete guided team onboarding that links login identity, tenant membership, role assignment and optional Staff/provider assignment without conflating records. Keep privileged identity/role administration separate from clinical staff-directory data.

## 3. Recommended delivery order

### U0 — Low-risk workflow improvements
- **Delivered:** provider name/designation appear in booking availability sessions and reschedule options. The availability-session contract includes both fields, and the booking/reschedule selectors render them.
- **Delivered:** Appointment Management explains when no active provider assignment exists for the selected department/date; booking distinguishes no published sessions from a session with no available slots.
- **Delivered:** Reception provides a permission-gated “Book appointment with selected patient” action that navigates to the existing booking panel without clearing the selected Patient.
- **Delivered:** Appointment Management, Queue and Billing auto-load their lists when the relevant workspace is active and a valid Department/date context is available. Multi-department contexts intentionally remain unloaded until the user selects a Department.
- **Delivered:** the last Department preference is stored in tab-scoped session storage per OIDC issuer/subject + Tenant + Hospital. It is restored only when the current API-filtered Department list still contains it; stale or inaccessible preferences are cleared; a multi-Department hospital never receives an arbitrary default. Merged in HeapCare.Web PR #126.
- **Delivered:** Hospital Overview setup checklist merged in Web PR #128 (`8805d98d9cd2429fc8469c558cb8459882d0bc42`); exact-head CI #46341197590 passed tests, build, Chromium E2E, OIDC suite discovery, Docker/CSP and Firefox/WebKit smoke.
- **Delivered:** consistent contextual explanations for disabled primary actions merged in Web PR #129 (`c271f3e0e7f1addecc77fd5ee46173523803c0fc`); exact-head CI #46357190565 passed all required unit/build/browser/Docker/accessibility checks.
- **Still required:** moderated workflow review with front-desk, billing and clinical users. Automated browser smoke is not evidence that a hospital user can complete each task unaided.

### U1 — Billing identity, documents and ledger foundation
- **Decision gate:** HeapCare.Doc #254 defines which finance/reception personas may see minimum patient identity, how `billing.invoice.read` and `patient.identity.read` must combine on the same active assignment, and the selected-hospital search boundary. Do not change DTOs, role grants or identity visibility before approval.
- **Document output — delivered:** Web PR #137 implements dedicated operational invoice and payment-receipt print layouts from existing immutable server DTOs. HeapCare.Doc #255 is closed as complete. The print views isolate the selected document and exclude PatientId/patient demographics. They are not statutory GST/tax invoices; generated PDF storage, statutory numbering/tax treatment and finance corrections remain outside this increment.
- Add a bounded patient-wise billing ledger/search API and UI only after #254 is approved and positive/negative PostgreSQL + Local real-Keycloak tests enforce same-assignment scope.
- Define post-issue adjustment, void, credit-note and refund domain events before exposing controls.

### U2 — Patient Chart and clinical history
- Add Patient Chart route and patient-history query.
- Add cross-visit encounter timeline with strict note visibility controls.
- Design structured vitals and allergy models.
- Design prescribing/investigation workflows as separate auditable clinical capabilities.

### U3 — Guided onboarding and workflow unification
- **Delivered:** Hospital Overview setup checklist (Web #128) and disabled-action prerequisite guidance (Web #129).
- **Delivered:** People & Access guided team onboarding in Web PR #144 (merge commit `b9bb44338e140d4c5605df0b428ff5b818bc4660`). The guide links the existing invitation form, current membership/role-scope review and optional Staff/provider directory. It explicitly distinguishes the OIDC sign-in identity, tenant membership/role assignments and operational workforce profile.
- **Scope boundary:** this is guidance and navigation, not a single automated provisioning wizard. It does not automatically link a staff profile to an OIDC identity or membership, send invitation email in the current environment, or establish provider credentials/clinical privileges.
- **Integrated Local acceptance delivered:** HeapCare.Local PR #60 merged as `a5c6b8081087079fafc0f9d4b5aee9d363cad3cf`; exact integrated run [#46388513271](https://github.com/HeapCare/HeapCare.Local/actions/runs/46388513271) passed both Local jobs. It verified nine-service Compose, real-Keycloak tenant/role/scope workflows, PostgreSQL restore for 39 tables, Chromium PKCE (15 passed), Firefox/WebKit six-role baselines (6 passed, 1 intentional skip each), successful FacilityViewer + Department-scoped FacilityManager create/render/revoke behavior, and full cleanup. The parent membership-list unmount was corrected in Web PR #146 (`00b99e40aeba080438e35f40d5dcc2bb4a124d2c`).
- **Still required:** first TenantAdmin invitation/activation remains approval-gated by the delegation worksheet/API #180. Complete moderated workflow review with front-desk, billing and clinical users. Automated browser smoke is not evidence that a hospital user can complete each task unaided; manual native accessibility acceptance remains open under Doc #201.
## 3.1 Current implementation verification — 2026-11-30

This update checks current HeapCare.Web/API main after the M3/M4 PR merges. These are source-code findings, not moderated hospital-user test results.

### U0 items already delivered

1. **Reception → booking handoff:** Reception offers “Book appointment with selected patient” only when a patient is selected and the current membership has appointment.manage. The App navigates to the existing booking workspace and retains the selected Patient in shared application state.
2. **Provider display:** the availability-session contract includes provider name and designation. Booking and rescheduling selectors render both.
3. **Provider/schedule empty states:** Appointment Management explains when there is no active provider assignment for the selected department/date. Booking distinguishes no published sessions from a session with no available slots.
4. **Automatic list loading:** Appointment Management loads appointments when active with read permission and a valid Department/date-range/status/provider-filter context. The inclusive range is capped at 31 local calendar days; provider narrowing uses the existing authorized staff directory, and list results carry the availability-session timezone. Queue loads when active with queue-read permission and a valid Department/date context. Billing loads eligible billable visits when active with invoice-read permission and a valid Department/business-date context. Manual refresh remains available.
5. **Department memory:** Web PR #126 is merged as `ac90298c559c63e95b38c5cd8dda9265d5f48b65`. The preference is scoped by OIDC issuer/subject, Tenant and Hospital, saved in tab-scoped session storage, and restored only if the selected Department remains in the current API-filtered list. If a stored Department is no longer authorized, HeapCare clears it; a multi-Department hospital remains unselected rather than choosing arbitrarily. Appointment Management, Billing and Clinical share the selected Department with the main workspace.
6. **Overview setup checklist:** Web PR #128 is merged as `8805d98d9cd2429fc8469c558cb8459882d0bc42`; it shows permission-aware setup status for Department structure, MRN policy, aggregate staff assignments, billing catalogue and manageable team memberships.
7. **Disabled-action prerequisites:** Web PR #129 is merged as `c271f3e0e7f1addecc77fd5ee46173523803c0fc`; Booking, Appointment Management, Billing, Queue, Patient Registration, Staff assignment and Clinical queue/signing actions now explain the next permitted step. Hints are hidden while Department/catalogue data is loading.

### U0 work that remains

- Conduct moderated workflow review with front-desk, billing and clinical users. Automated browser smoke is not evidence that a hospital user can complete each task unaided.
- Conduct moderated workflow review with front-desk, billing and clinical users. Automated browser smoke is not evidence that a hospital user can complete each task unaided.

### U1/U2/U3 gaps remain open

The remaining U1/U2/U3 gaps are patient identity visibility and patient-wise ledger search (blocked by #254), Patient Chart/longitudinal clinical history, financial correction events, guided onboarding and clinical capabilities such as structured vitals/allergies, prescriptions and diagnostic orders. Operational invoice/receipt print views and bounded appointment date-range/provider search are delivered; this does not imply generated PDF storage, statutory GST/tax compliance, patient-wise ledger access, patient identity search or clinical readiness. Those remaining capabilities need their separate data, permission, clinical, financial and pilot decisions; do not mark them delivered based on the completed print/search increments.
## 4. Non-negotiable design guardrails

- Preserve tenant, hospital and department isolation. No cross-tenant patient or billing search.
- Keep patient identity behind the appropriate identity-read permission; do not infer that invoice-read means patient-identity-read.
- Do not expose clinical note content to reception or billing users by default.
- Preserve patient identity confirmation in the Clinical workflow.
- Keep signed notes immutable; corrections remain append-only amendments with author and reason.
- Keep issued invoices and recorded payments immutable. Corrections must be auditable financial events with reason, actor, time and any required approval.
- Do not add GST/tax fields or claim tax compliance until hospital tax applicability and invoice configuration have been defined.
- Do not add phone/gender to print templates until patient data collection, validation and access rules exist.
- UI convenience must not bypass permission checks or weaken the M2 assignment-aware authorization model.

## 5. Source files reviewed

- HeapCare.Api: `BillingEndpoints.cs`, `BillingContracts.cs`, `BillingService.cs`, `AppointmentEndpoints.cs`, `AppointmentContracts.cs`, `QueueContracts.cs`, `PatientEndpoints.cs`, `PatientContracts.cs`, `OpdEncounterEndpoints.cs`, `OpdEncounterContracts.cs`, `OpdEncounterService.cs`, `OpdEncounterEntities.cs`.
- HeapCare.Web: `BillingWorkspace.tsx`, `AppointmentBookingWorkspace.tsx`, `AppointmentManagement.tsx`, `ReceptionWorkspace.tsx`, `QueueWorkspace.tsx`, `QueueEntryRow.tsx`, `ClinicalQueueRow.tsx`, `HospitalOverview.tsx`, `PatientRegistrationWorkspace.tsx`, `PatientSearchResults.tsx`, `src/app/App.tsx`, `src/styles.css`, `src/api/heapcare.ts`.

This review and the 2026-11-30 status update identify source-backed implementation gaps; they do not replace a moderated usability study with hospital users or legal/clinical approval of financial and clinical workflows.
