# OPD-to-IPD patient-care continuity

**Status:** Product workflow proposal for review; not an approved clinical protocol or enabled production workflow.  
**Tracking:** [HeapCare.Doc #264](https://github.com/HeapCare/HeapCare.Doc/issues/264)  
**Bridges:** [Doctor / prescribing #245](https://github.com/HeapCare/HeapCare.Doc/issues/245), [IPD / ADT #200](https://github.com/HeapCare/HeapCare.Doc/issues/200), [Patient identity and billing visibility #254](https://github.com/HeapCare/HeapCare.Doc/issues/254).  
**Audience:** Product, API, Web, Local QA, hospital operations, medical administration, nursing, pharmacy, diagnostics, finance and security/privacy reviewers.

> This specification describes product workflow and software boundaries. It is not a clinical guideline, admission protocol, prescribing recommendation, or legal/compliance opinion. A pilot hospital's qualified clinical and operational authorities must approve the policies and catalogues before real-patient activation.

## 1. Product direction

HeapCare should be navigated around **the patient and the work to complete**, not around internal administration modules. A person arriving at a hospital should have one governed patient identity, a registration at the selected Hospital, a series of care episodes and a traceable history. Reception, doctors, admission staff, nurses, pharmacists, diagnostics and cashiers should each see the next task that their permissions allow.

The same patient may have multiple OPD encounters and IPD admissions over time. These are related clinical/operational records, not one mutable visit record.

The primary continuity chain is:

~~~mermaid
flowchart TD
  P[Patient master] --> R[Hospital patient registration]
  R --> A[Appointment or walk-in]
  A --> Q[Reception queue]
  Q --> O[OPD encounter]
  O --> D{Doctor disposition}
  D -->|Outpatient care| RX[Signed OPD prescription]
  RX --> PH[Pharmacy fulfilment]
  D -->|Admission recommended| AR[Admission request]
  AR --> AD[Authorized admission decision]
  AD --> IPD[IPD admission episode]
  IPD --> BED[Bed placement and movement]
  BED --> CARE[IPD encounters, orders and nursing care]
  CARE --> DIS[Clinical discharge]
  DIS --> FU[Follow-up and continued care]
  O --> TL[Patient care timeline]
  RX --> TL
  AR --> TL
  IPD --> TL
  CARE --> TL
  DIS --> TL
~~~

## 2. Current implementation boundary (verified 1 December 2026)

### Available foundations

- Patient master and hospital-specific patient registration.
- OPD appointment, availability, walk-in and queue workflows.
- Queue-linked OPD encounter with draft note, signing, closure and append-only amendments.
- Initial, summary-only OPD visit-history timeline after explicit patient identity confirmation.
- Initial OPD service catalogue, invoice, payment, receipt and daily collection functions.
- IPD API for admission creation from an existing same-Hospital registration, paginated/list/detail, first-bed placement and same-Hospital transfer. These endpoints remain fail-closed because IPD permissions are not granted.
- Staff/provider profiles and hospital/department assignments.
- OIDC/Keycloak, tenant membership, scoped role assignments and audit infrastructure.

### Not yet available or not approved

- A fully verified doctor account and active clinical privilege lifecycle. Clinician identity/credential metadata is in API PR #184, which must pass current-head API and Docker CI before merge; no clinical permission grant is enabled.
- Prescription authoring, signing, cancellation/reissue and pharmacy hand-off.
- Approved diagnosis, medication and clinical observation catalogues.
- Admission recommendation/request and a governed conversion into an IPD episode.
- IPD cancellation and discharge routes and approved positive role matrix.
- IPD doctor progress notes, nursing observations/care plans/MAR and inpatient medication orders.
- Lab/radiology orders, specimen/imaging workflows and result review.
- IPD billing, deposits, payer/insurance and finance close-out.
- A unified patient care timeline and task-oriented workspaces across these domains.

Do not describe a schema, permission constant, API route or planned UI as a usable hospital workflow unless its role/scope authorization, browser journey and integrated acceptance also pass.

## 3. Patient and care-episode identity model

Keep one Patient master. Registration is Hospital-specific and remains the precondition for a local OPD/IPD workflow.

Recommended relationships:

- Patient: long-lived person identity within the tenant/patient identity policy.
- HospitalPatientRegistration: a patient's registration at one exact Hospital.
- Appointment / QueueEntry: operational arrival/scheduling context.
- OPD Encounter: one outpatient clinical interaction linked to the registration and its source queue/appointment context.
- AdmissionRequest: a clinician-originated recommendation/request linked to an OPD encounter and the same registration.
- InpatientAdmission: a separate inpatient episode created only after the authorized admission decision.
- BedPlacement: time-bounded placement history for the inpatient episode.
- IPD Clinical Encounter / progress note: a separate clinical interaction during the inpatient episode.
- MedicationRequest / Prescription: clinician-authored order with its own lifecycle; outpatient and inpatient intent must not be conflated.
- MedicationDispense: pharmacy fulfilment event, separate from prescription authoring.
- MedicationAdministration: future nursing/caregiver MAR event, separate from dispensing.
- DischargeSummary: signed clinical summary linked to the inpatient episode.
- BillingAccount / Invoice / Payment: separate financial records correlated to the relevant visit or inpatient episode.

An OPD encounter must never be converted by overwriting its type or deleting its source queue linkage. The admission request and IPD episode are additional linked records. The timeline makes their relationship clear.

## 4. End-to-end target workflow

### A. Arrival and reception

1. Patient arrives at the selected hospital.
2. Reception searches within the selected Hospital or registers a new patient.
3. Reception verifies minimum identity details and the HospitalPatientRegistration.
4. Patient books an appointment or is registered as a walk-in.
5. Reception records arrival/check-in, receives a queue token and routes the patient to the appropriate service/department.
6. Queue rows continue to show the minimum operational information required; patient identity is revealed only through explicitly authorized actions.

Reception must not get clinical note, diagnosis or prescription privileges just because it can register and queue patients.

### B. Doctor consultation

1. Doctor signs in using an individual OIDC identity.
2. Workspace resolves the active tenant, Hospital and Department memberships plus the applicable verified staff profile and clinical privileges.
3. Doctor sees assigned appointments, waiting queue, in-progress work and permitted follow-ups/results.
4. Doctor opens the patient through the appointment/queue context, confirms identity and reviews permitted Patient Chart sections.
5. Doctor starts/resumes the OPD encounter and records history, examination, observations, assessment and plan.
6. Doctor chooses a disposition:
   - outpatient treatment and follow-up;
   - diagnostic investigation / procedure request;
   - referral to another service;
   - request for inpatient evaluation/admission;
   - emergency escalation under the hospital's separately approved emergency pathway.
7. Each action is independently authorized and audited.

### C. Outpatient treatment branch

1. Doctor chooses an item from the hospital-approved medication catalogue.
2. Doctor enters the approved prescription details, reviews and signs the prescription.
3. The signed prescription becomes immutable and attributed to the doctor and active privilege context.
4. HeapCare creates an idempotent hand-off to the selected pharmacy work queue.
5. Pharmacist validates and records full/partial dispense, unable-to-fulfil or return events. Pharmacy cannot rewrite the signed prescription.
6. Doctor sees only the allowed fulfilment status and reviews any exception.
7. Doctor records follow-up instructions and closes the OPD encounter under the approved workflow.

A signed prescription is not proof of dispensing or administration. Do not auto-select a medicine, calculate a dose, infer allergies or create a pharmacy stock movement as a side effect of signing.

### D. OPD-to-IPD admission branch

The doctor makes a clinical recommendation; authorized admission staff execute the administrative admission decision. Do not silently create an inpatient admission or reserve/occupy a bed simply because a doctor selected "admit".

1. Doctor records an admission recommendation/request from the active OPD encounter. It includes the source encounter, patient registration, Hospital, requested service/department, reason/indication, urgency and other hospital-approved fields.
2. The request enters an admission work queue visible to authorized admission/bed-management personnel and permitted clinicians.
3. Admission staff review request completeness and eligibility under hospital policy; the system records acceptance, rejection, return-for-information, cancellation or waitlist decision with reason and actor.
4. The admission workflow checks that the patient has an active registration at the exact Hospital and that the request belongs to the same patient, tenant and Hospital.
5. When accepted, the system creates one InpatientAdmission with a permanent link to the AdmissionRequest and source OPD encounter.
6. An authorized bed manager finds an eligible bed. The bed workflow distinguishes available, reserved, occupied, blocked and cleaning/turnover states only after operations approves those states and rules.
7. Bed assignment atomically creates one active placement. Concurrency controls prevent two active occupants. A transfer closes the prior placement and opens the next placement atomically.
8. If no suitable bed exists, keep an explicit accepted/waitlisted/awaiting-bed state according to approved policy. Do not report the patient as physically admitted to an occupied bed.
9. Admission staff and the doctor can see the shared request/admission status within their own scopes. Reception sees only the operational status it needs; it does not gain chart access.

~~~mermaid
flowchart TD
  O[OPD encounter] --> D[Doctor assesses and recommends admission]
  D --> R[Admission request linked to patient, registration and OPD encounter]
  R --> Q[Authorized admission work queue]
  Q --> V{Policy and eligibility review}
  V -->|Needs information| H[Return for clarification]
  H --> Q
  V -->|Rejected| X[Reject with reason and audit]
  V -->|Accepted| A[Create IPD episode exactly once]
  A --> B{Suitable bed available?}
  B -->|Yes| P[Assign bed transactionally]
  B -->|No| W[Waitlist / awaiting-bed state]
  W --> B
  P --> C[IPD care begins]
  C --> T[Transfer with placement history]
  T --> C
  C --> U[Clinical discharge workflow]
  U --> F[Close active placement and admission]
  F --> G[Follow-up and patient timeline]
~~~

AdmissionRequest state names are proposals, not final approved policy. The exact state machine, mandatory information, urgency, admission-before-bed, waitlist and cancellation rules must be approved by hospital operations and qualified clinical owners.

### E. Inpatient care and discharge

During the stay:

- Doctors document IPD progress notes and clinically approved orders.
- Nurses document assessments, observations, care plans and medication administration under separate permissions.
- Pharmacy reviews inpatient medication requests and records dispensing separately from administration.
- Lab/radiology teams work from authorized order queues, capture specimen/imaging status and validate/report results.
- Bed management handles transfer, block, readiness and occupancy operations.
- Billing captures approved charges against the inpatient episode without writing clinical records.

At discharge:

1. Authorized clinician reviews the patient's inpatient course and completes the discharge summary.
2. Doctor performs medication reconciliation. Existing OPD prescriptions are not automatically converted to inpatient orders or copied as discharge medicines without review.
3. Follow-up, referral and return precautions are documented according to approved clinical templates.
4. Clinician signs the discharge summary; signed content is immutable and corrections are attributable.
5. Authorized admission staff record the operational discharge, close the active bed placement and preserve movement history.
6. Financial staff record the final account disposition, payment, refund, credit or approved outstanding balance according to finance policy.
7. Patient timeline shows the OPD encounter, admission request, inpatient episode, clinical events, orders, results, discharge and follow-up.

Clinical discharge and financial settlement are separate decisions. Do not make an API payment failure block a clinically necessary discharge. The hospital must approve the financial disposition and exception policy.

## 5. Personas and access boundaries

These are target personas; not all are current system roles.

| Persona | Main tasks | Must not receive automatically |
|---|---|---|
| PatientRegistrar / Reception | Registration, appointment, arrival, queue and operational status | Clinical notes, diagnosis, prescription signing |
| Doctor / Consultant | OPD/IPD assessment, diagnoses, prescribing, clinical admission recommendation and discharge summary within privileges | Pharmacy stock/dispense mutation, nursing MAR, unrestricted cross-hospital search |
| Medical administration / Credential reviewer | Verify credential evidence and grant/revoke clinical privileges | Patient chart access solely because they administer credentials |
| Admission / Bed Manager | Review requests, execute approved admission, allocate/transfer beds and operational discharge | Clinical signing/prescribing |
| Nurse | Nursing assessment, observations, care plan and MAR under approved scope | Doctor-only prescribing/signing unless separately approved |
| Pharmacist | Validate prescription, dispense, partial supply, returns and inventory movement | Edit doctor's signed prescription or unrelated clinical chart sections |
| Laboratory / Radiology | Accept authorized orders, process specimens/imaging, validate and release results | Unrelated clinical notes or finance |
| Cashier / Billing | Estimates, invoices, payments, refunds/adjustments, receipts and account disposition | Clinical notes, diagnoses or prescriptions |
| HospitalAdmin | Facility and access administration | Clinical authority by implication |
| PlatformOperator | Platform lifecycle/support | Tenant patient/clinical access by implication |

Do not introduce a single catch-all "Staff" role with every hospital permission. A person may hold multiple separately scoped assignments, but each permission and its resource scope must be satisfied by the same active assignment. Clinical privilege is a further gate for clinical acts.

## 6. Core domain invariants

1. One Patient master; no duplicate patient creation during OPD-to-IPD conversion.
2. The admission request, admission and every downstream record must belong to the same Tenant, Hospital and patient registration; cross-Hospital conversion is not implicit.
3. Admission request is not an admission. Accepted admission is not proof of bed occupancy. Bed placement is its own explicit event.
4. OPD encounter and signed content remain intact. IPD is a new episode, not a rewrite of OPD.
5. One admission request can produce at most one IPD admission. Retry/idempotency must return the existing linked result or a conflict, never create a duplicate.
6. A bed has at most one active occupant. Admission, bed assignment, transfer and discharge protect concurrent writers.
7. Every transition has an authorized actor, reason where required, timestamp and auditable outcome.
8. Prescription authoring, pharmacy dispensing and medication administration are separate state machines.
9. OPD medication is reconciled before IPD orders; no silent prescription-to-inpatient-order conversion.
10. Clinical signatures and prescription snapshots are immutable. Corrections use cancellation/reissue or append-only amendments with lineage.
11. Clinical, pharmacy, nursing, diagnostic, reception and financial access are independently permissioned.
12. Logs, traces and metrics contain safe metadata only, never patient names, note text, prescription instructions, tokens or secrets.

## 7. Proposed FHIR/ABDM alignment

Design new contracts so that future interoperability is not blocked by internal IDs and one-off payload shapes. Evaluate the ABDM FHIR R4 implementation guide and the current published profile package when defining mappings for patients, encounters, conditions, observations, medication requests/dispenses/administrations, service requests and diagnostic reports.

References:
- [FHIR R4 resource list](https://www.hl7.org/fhir/R4/resourcelist.html)
- [ABDM FHIR Implementation Guide](https://www.nrces.in/ndhm/fhir/r4/)

This is an architecture direction, not a claim that HeapCare is currently ABDM integrated, certified or compliant. Any future sandbox, consent and security acceptance must be tracked independently.

## 8. Delivery and acceptance sequence

### Workstream 0 — Stabilize current foundations

- Resolve the open API #184 CI regression and get exact-head API tests/Docker verification green.
- Complete the review/merge path for Web #154, API #185 and Local #65.
- Run Local integrated acceptance against exact candidate API/Web SHAs and preserve screenshots, test reports and telemetry.
- Keep all clinician and IPD access fail-closed until the explicit approval and positive-path test gates are met.

### Workstream 1 — Doctor vertical slice (#245)

- Verify individual doctor identity linked to staff/provider profile.
- Complete credential evidence and hospital/department privilege approval.
- Deliver doctor worklist, Patient Chart, consultation, approved diagnoses and signed OPD prescription.
- Add idempotent pharmacy hand-off and separate dispense events.
- Validate synthetic real-Keycloak doctor journey and denied roles/scopes.

### Workstream 2 — Admission request bridge (#264)

- Define and approve AdmissionRequest states, mandatory fields, admission authority and exception/waitlist rules.
- Add AdmissionRequest persistence/API linked to source OPD encounter and Hospital registration.
- Add request review/accept/reject/return/waitlist/cancel operations with explicit permission and audit attribution.
- Convert accepted request into one IPD admission through a transaction/idempotent operation.
- Expose status in the Doctor, Reception and Admission workspaces with minimum-necessary information.
- Add concurrency, tenant/Hospital, stale/retry, cross-role and PostgreSQL migration tests.

### Workstream 3 — IPD completion (#200 and dependents)

- Finish cancellation and discharge routes/services under approved policy.
- Define bed reservation/readiness/blocked/cleaning/transfer rules.
- Deliver IPD doctor documentation, nursing, observations, orders and MAR as independently approved modules.
- Add IPD pharmacy and diagnostics hand-offs.
- Add approved discharge summary, medication reconciliation and follow-up.
- Add IPD billing/financial disposition as a separate finance workflow.

### Workstream 4 — Patient-centred Web workspaces

- Patient overview/timeline with OPD and IPD care episodes.
- Doctor workspace with contextual tasks and clinical actions.
- Admission work queue and bed-management workspace.
- Nursing, pharmacy, diagnostics and cashier worklists when their APIs are ready.
- A shared page context shows selected Hospital, Department, patient, care episode and current status.
- Task-oriented navigation and in-context prerequisites replace unnecessary navigation through administration modules.

### Workstream 5 — Integrated acceptance and pilot gate

- Real-Keycloak synthetic user journeys for Reception, Doctor, Admission/Bed Manager, Nurse, Pharmacist, Lab/Radiology and Cashier.
- Full positive/negative tenant, hospital and department scope matrix.
- PostgreSQL fresh install/upgrade, migration/model drift, concurrency, idempotency and rollback.
- Browser evidence and screenshots at desktop, tablet and mobile sizes.
- Manual accessibility acceptance and moderated task-based usability tests with hospital personnel.
- Clinical, medical-administration, nursing, pharmacy, diagnostics, operations, finance and security/privacy sign-off before real-patient activation.

## 9. Product usability acceptance

A first-time user should not need to understand API module names, permission codes, tenant membership internals or role-assignment records to perform daily hospital work.

Every workspace should answer:

- Which Hospital and Department am I working in?
- Which patient and care episode am I acting on?
- What is the current state?
- What is my next permitted action?
- What is blocked, why, and who can resolve it?
- What record will be created or changed?
- Where can I see its status and history?

The key moderated tasks should be: register a walk-in, check in an appointment, start a consultation, sign a prescription, request admission, allocate a bed, transfer a patient, record nursing care, dispense medicine, review a diagnostic result, discharge a patient and prepare the final account. A participant should complete their role's tasks without being taught internal module structure.

## 10. Explicit non-goals for this increment

Do not claim or implement as part of this bridge without separate product work:
- ICU/critical-care protocols, OT scheduling, dialysis, blood bank and advanced procedure management.
- PACS/DICOM, external LIS/RIS/analyzer integration.
- Insurance/TPA/NHCX claims and payer adjudication.
- ABHA/ABDM record exchange, consent manager, HPR/HFR onboarding or UHI integration.
- Patient portal, telemedicine or mobile application.
- Statutory GST/tax invoice certification or legal/finance approval.

Model stable integration boundaries where appropriate, but do not build fake/placeholder workflows that appear operational.

## 11. Definition of done

The integrated journey is complete only when:

- Reception can register/queue and route a patient without clinical access.
- A credentialed, privileged doctor can complete an OPD encounter and either sign an outpatient prescription or create an admission request.
- An authorized admission user can review the request and create one IPD episode for the same patient and Hospital registration.
- Bed allocation and transfers preserve one active occupant and complete placement history.
- Authorized inpatient clinicians and nurses can document the approved care workflow.
- Pharmacy and diagnostics execute their own authorized work and return attributable statuses.
- Clinical discharge, bed release, final financial disposition and follow-up are separately recorded and linked.
- Patient Chart displays a coherent, permissioned timeline without flattening or overwriting clinical records.
- No unauthorized role can perform clinical, dispensing, nursing, admission, finance or cross-scope actions.
- Exact-head API/Web/Local/Database checks pass, evidence is captured, and human clinical/operational/usability approvals are recorded.

**No release or pilot claim may be made from partial backend implementation alone.**
