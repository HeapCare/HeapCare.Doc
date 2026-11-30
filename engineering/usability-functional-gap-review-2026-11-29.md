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

**Confirmed gaps**
- The Appointments navigation already renders both the initial-booking workspace and Appointment Management (schedule publishing, listing, rescheduling and cancellation). Reception is the patient search/selection workspace. The selected Patient is held in shared App state and remains available when navigating to Appointments, unless the tenant/hospital context or patient search is reset. The user still has to navigate from Reception to Appointments; there is no booking action directly on each Reception search result.
- The booking session selector renders session times only. AvailabilitySessionDto exposes ProviderStaffId but not provider display name/designation.
- The appointment list route requires DepartmentId and a single local date. It supports a status filter and pagination, but not patient ID/name/MRN, provider or date-range search.
- Appointment list rows show truncated patient and provider IDs rather than readable display names.
- In the booking workspace, the receptionist must select an existing patient, department and date, then explicitly find availability, select a session/slot and confirm booking.

**Backlog**
1. Keep booking and schedule management together under the existing Appointments navigation. Reduce the Reception-to-Appointments handoff with a clearly labelled “Book appointment” action after patient selection that navigates to the existing booking panel while preserving the selected patient. Add Patient Chart quick-book actions when the chart exists.
2. Include provider display name and designation with session time, both when booking and rescheduling.
3. Extend appointment search with patient, MRN, provider, date range and status while preserving tenant/hospital/department scope and permission checks.
4. Provide inline prerequisite guidance: no eligible provider assignment, no schedule, no available slots, patient not selected or department not selected. Link the message to the appropriate setup action.
5. Provide a patient-facing next-appointment lookup through the Patient Chart rather than making staff infer this from a department/date list.

### 2.4 Overall usability and mental model

**Confirmed / partly confirmed**
- The primary navigation separates Reception, Patient Registration, Appointments, Staff, Queue, Billing, Facilities, Memberships and Roles & Permissions. Keycloak identity, tenant membership and clinical Staff are separate domain concepts and screens.
- Queue, Clinical queue, Billing visit selection and Appointment Management require explicit load/refresh actions. Billing defaults its date and first Department but does not automatically load billable visits.
- Department defaults are inconsistent. The shared App selects a Department automatically only when exactly one Department is available; for multiple Departments it leaves the selection blank. Billing selects the first Department, but still requires the operator to load visits manually.
- **Correction:** Hospital Overview already auto-refreshes its appointment, queue and collection metrics when its inputs change. However, for multi-department hospitals the operator must choose a Department before department-specific metrics can load. Overview currently presents metrics and shortcuts, not a hospital setup checklist.
- Some disabled actions have supporting guidance, such as the booking instruction and the required cancellation reason. There is no consistent one-line disabled-state explanation for every primary action.

**Backlog**
1. Patient-first workflow: select/register patient once, then offer Book Appointment, Walk-in Queue, Open Clinical Note, View Bill and Collect Payment actions according to permissions.
2. Add a hospital onboarding checklist to Overview: facilities, patient identifier policy, staff/provider assignments, service catalogue, schedules and team access.
3. Use a safe Department default strategy: remember the last valid Department per user/hospital and otherwise ask the user to choose. Do not select an arbitrary Department in a multi-department hospital.
4. Auto-load today's queue/appointment/visits when a valid context is available, with loading indicators, cancellation of stale requests and explicit manual refresh.
5. Add consistent contextual hints for disabled primary actions. The hint should identify the missing prerequisite and the next permitted action.
6. Create a guided team onboarding flow that links login identity, tenant membership, role assignment and optional Staff/provider assignment without conflating the records. Keep privileged identity/role administration separate from clinical staff-directory data where permissions differ.

## 3. Recommended delivery order

### U0 — Low-risk workflow improvements
- **Delivered:** provider name/designation appear in booking availability sessions and reschedule options. The availability-session contract includes both fields, and the booking/reschedule selectors render them.
- **Delivered:** Appointment Management explains when no active provider assignment exists for the selected department/date; booking distinguishes no published sessions from a session with no available slots.
- **Delivered:** Reception provides a permission-gated “Book appointment with selected patient” action that navigates to the existing booking panel without clearing the selected Patient.
- **Delivered:** Appointment Management, Queue and Billing auto-load their lists when the relevant workspace is active and a valid Department/date context is available. Multi-department contexts intentionally remain unloaded until the user selects a Department.
- **Delivered:** the last Department preference is stored in tab-scoped session storage per OIDC issuer/subject + Tenant + Hospital. It is restored only when the current API-filtered Department list still contains it; stale or inaccessible preferences are cleared; a multi-Department hospital never receives an arbitrary default. Merged in HeapCare.Web PR #126.
- **Still open:** consistent contextual explanations for disabled primary actions and a Hospital Overview setup checklist.
- Keep Overview's existing auto-refresh behavior; the setup checklist remains a separate guided-onboarding task.

### U1 — Billing identity, documents and ledger foundation
- Decide identity permission requirements and safe fallback.
- Add patient identity to billing visit/record views for authorized users.
- Implement an immutable invoice print/PDF view and a payment receipt print/PDF view.
- Add patient billing ledger/search API and UI.
- Define post-issue adjustment, void, credit-note and refund domain events before exposing controls.

### U2 — Patient Chart and clinical history
- Add Patient Chart route and patient-history query.
- Add cross-visit encounter timeline with strict note visibility controls.
- Design structured vitals and allergy models.
- Design prescribing/investigation workflows as separate auditable clinical capabilities.

### U3 — Guided onboarding and workflow unification
- Add Overview setup checklist.
- Bring booking and management into one Appointments experience.
- Add guided team onboarding.
- Complete usability testing with real front-desk, billing and clinical users.

## 3.1 Current implementation verification — 2026-11-30

This update checks current HeapCare.Web/API main after the M3/M4 PR merges. These are source-code findings, not moderated hospital-user test results.

### U0 items already delivered

1. **Reception → booking handoff:** Reception offers “Book appointment with selected patient” only when a patient is selected and the current membership has appointment.manage. The App navigates to the existing booking workspace and retains the selected Patient in shared application state.
2. **Provider display:** the availability-session contract includes provider name and designation. Booking and rescheduling selectors render both.
3. **Provider/schedule empty states:** Appointment Management explains when there is no active provider assignment for the selected department/date. Booking distinguishes no published sessions from a session with no available slots.
4. **Automatic list loading:** Appointment Management loads appointments when active with read permission and a valid Department/date/status context. Queue loads when active with queue-read permission and a valid Department/date context. Billing loads eligible billable visits when active with invoice-read permission and a valid Department/business-date context. Manual refresh remains available.
5. **Department memory:** Web PR #126 is merged as ac90298c559c63e95b38c5cd8dda9265d5f48b65. The preference is scoped by OIDC issuer/subject, Tenant and Hospital, saved in tab-scoped session storage, and restored only if the selected Department remains in the current API-filtered list. If a stored Department is no longer authorized, HeapCare clears it; a multi-Department hospital remains unselected rather than choosing arbitrarily. Appointment Management, Billing and Clinical share the selected Department with the main workspace.

### U0 work that remains

- Add consistent prerequisite explanations for disabled primary actions across modules.
- Add a hospital setup checklist to Overview (facility hierarchy, patient identifier policy, staff/provider assignments, service catalogue, schedules and team access).
- Conduct moderated workflow review with front-desk, billing and clinical users. Automated browser smoke is not evidence that a hospital user can complete each task unaided.

### U1/U2/U3 gaps remain open

The billing, Patient Chart, longitudinal clinical history and guided onboarding gaps described above remain open. In particular, the merged U0 changes do not add patient-wise ledger search, invoice print/PDF, financial correction events, patient-chart history, structured vitals/allergies, prescriptions or diagnostic orders. Those need their separate data, permission, clinical and financial design decisions; do not mark them as delivered based on the U0 navigation/selection improvements.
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
