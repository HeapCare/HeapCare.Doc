# Doctor login, consultation and electronic-prescribing workflow

**Status:** Proposed product and clinical workflow specification; not an implemented or production-approved prescribing system.  
**Owner group:** HeapCare Product & Engineering with pilot-hospital medical administration, clinicians, pharmacy, nursing, privacy and security reviewers.  
**Tracking:** [Doctor clinical workflow epic #245](https://github.com/HeapCare/HeapCare.Doc/issues/245), [API #179](https://github.com/HeapCare/HeapCare.Api/issues/179), [Web #121](https://github.com/HeapCare/HeapCare.Web/issues/121), [Local acceptance #57](https://github.com/HeapCare/HeapCare.Local/issues/57).  
**Related:** [ADR-021](../../architecture/decisions/ADR-021-doctor-identity-clinical-privileges-and-prescriptions.md), [ADR-015](../../architecture/decisions/ADR-015-opd-encounter-and-clinical-documentation-boundaries.md), [staff/provider workflow](staff-and-provider-management.md), [Product Blueprint](../blueprint-v1.md).

> This document describes the target workflow. It is not a clinical guideline, prescribing recommendation, legal opinion, or claim of regulatory compliance. A qualified hospital medical authority must approve prescribing policy, medication catalogues, clinical templates, professional verification, retention and operating rules before real-patient use.

## 1. Current state — what exists and what does not

### Implemented foundation
- Individual OIDC/Keycloak authentication is available and a tenant membership can be provisioned with the current ClinicalUser role.
- ClinicalUser can see its assigned operational queue, retrieve the patient identity linked to a known encounter and explicitly confirm identity.
- A queue-linked OPD encounter can be created/resumed, drafted, signed, closed and amended through an append-only amendment record.
- Signed note content is immutable through normal update operations; amendments retain author, time and reason.
- Clinical routes enforce tenant, hospital and department scope and use attributable audit metadata.

### Not yet implemented
- A verified staff/provider-profile-to-login identity association.
- Professional credential evidence review and facility-specific clinical privilege approval.
- A dedicated doctor dashboard and complete Patient Chart/longitudinal history.
- Structured diagnosis catalogue and governed clinical terminology.
- Electronic prescription authoring, signature, cancellation/reissue and prescription history.
- Medication catalogue/formulary integration, pharmacy work queue, validation and dispensing.
- Laboratory/radiology order authoring and results worklists.
- Nursing observations, care plans and Medication Administration Record (MAR).

**Important:** the current ClinicalUser membership is an administrative authorization role, not proof that the person is a licensed/credentialed doctor. A doctor may use an individually provisioned ClinicalUser login for the existing OPD note workflow, but prescribing must remain unavailable until the additional identity, privilege, API, UI and hospital-approval gates are complete.

## 2. Product outcome

A doctor has an individual login, a verified workforce profile, explicit hospital/department clinical privileges and a patient-centred workspace. The doctor can review the authorized patient chart, document a consultation, add approved diagnoses, create and sign an electronic prescription, place permitted diagnostic orders, hand work to pharmacy/laboratory/radiology and complete follow-up.

The doctor remains the decision-maker. HeapCare records and routes clinician-authored decisions; it must not autonomously diagnose, prescribe, calculate a dose, recommend treatment or replace professional judgement.

## 3. Actors and responsibility boundaries

| Actor | Primary responsibility | Must not inherit automatically |
|---|---|---|
| Doctor / consultant | Assess patient, document encounter, create/sign prescriptions and diagnostic orders within approved privilege | Pharmacy stock/dispensing, nursing MAR, unrestricted patient search or every hospital |
| Hospital medical administration / credentialing reviewer | Verify credential evidence and approve facility/service-specific privileges | Patient clinical chart access merely because credentials are administered |
| HospitalAdmin | Configure approved users, profiles, locations and delegated access | Doctor prescribing, clinical notes or patient chart access solely from administration |
| PatientRegistrar / Reception | Register patient, appointment, arrival and queue | Clinical notes, diagnoses or prescribing |
| Nurse | Triage/observations, nursing documentation, care plan and later MAR | Doctor-only diagnosis/prescription signing unless a separately approved privilege exists |
| Pharmacist | Review valid signed prescriptions, record dispense/partial dispense/return and stock traceability | Edit the doctor's signed prescription or general clinical chart access |
| Lab / Radiology staff | Process authorized orders and validate results/reports | Unrelated clinical notes, billing or general patient search |
| Cashier / Billing | Estimates, invoices, payment, receipts and financial corrections | Clinical notes, prescriptions or diagnosis |
| Auditor | Purpose-limited, approved audit review | Clinical payload access by default |
| PlatformOperator / TenantAdmin | Platform or organization administration | Tenant clinical access or prescribing |

Job titles are not authorization grants. The final technical design may use a Doctor permission template or an approved Doctor role code, but no role name or permission grant is fixed until the pilot hospital approves the clinical responsibility matrix.

## 4. Doctor identity and account provisioning

1. HospitalAdmin or an authorized onboarding administrator creates/updates the tenant-owned staff/provider profile with minimum operational fields.
2. The doctor receives an individual identity-provider invitation through the approved provider lifecycle. Shared department accounts are prohibited.
3. The doctor authenticates through OIDC. HeapCare binds the authenticated principal by the validated issuer plus subject, not by email alone.
4. An approved identity-linking workflow associates the external identity with the correct staff/provider profile and membership. The link is attributable and auditable.
5. A restricted credentialing workflow records the credential source, verification outcome, verifier, timestamp, effective/expiry dates and secure evidence reference. Sensitive evidence is not placed in ordinary staff APIs or telemetry.
6. The hospital medical-governance authority approves clinical privileges by tenant, hospital, department/service, privilege type and effective period.
7. Only approved and active privilege assignments can authorize the corresponding clinical actions.
8. Suspension, expiry, profile deactivation or privilege revocation denies new privileged actions. Historical signed records remain preserved and are readable only under applicable retention and access policy.

A designation such as “Cardiologist” or “Consultant” is descriptive metadata. It never proves identity, qualification, registration or clinical privilege.

## 5. Doctor start-to-finish OPD journey

**Fictional example:** Dr. Ananya Deshmukh works in the Cardiology department at Sunrise Multispeciality Hospital, Akola. Mrs. Meera Kulkarni arrives for a scheduled consultation. All names and clinical data in this example are fictional.

1. **Sign in.** Dr. Ananya uses her individual identity-provider account and completes the approved authentication flow.
2. **Select context.** HeapCare shows only the tenant, hospital and department scopes attached to her active role assignments and privileges.
3. **Review worklist.** She sees appointments, in-progress queue tokens, assigned consultations, follow-ups and outstanding results permitted for her role.
4. **Open a patient from context.** She opens the patient from an authorized appointment, queue item or encounter—not an unrestricted cross-hospital search.
5. **Confirm identity.** The workspace displays the identity linked to the encounter/registration and requires explicit confirmation before clinical content is opened.
6. **Review the Patient Chart.** She sees only authorized sections: relevant demographics, previous encounters, signed notes, allergies/intolerances, current medication history, observations and validated results. Billing is a separately permissioned section.
7. **Start/resume the encounter.** The encounter is bound to the same tenant, hospital, department, patient registration and queue/appointment context.
8. **Record the consultation.** She documents complaint, history, examination, assessment and plan; records approved observations; selects a diagnosis from the hospital-approved catalogue where enabled.
9. **Create a prescription.** She selects an active item from the approved medication catalogue and enters the approved fields. The application validates completeness and privilege; it does not choose a medicine or dose.
10. **Review and sign.** She reviews the encounter and prescription, then signs each artifact using her authenticated identity and active clinical privilege.
11. **Route the prescription.** The signed prescription is sent through an idempotent hand-off to the selected authorized pharmacy work queue. The doctor does not edit pharmacy stock or dispense records.
12. **Place diagnostic orders.** She orders approved laboratory/radiology investigations. The corresponding department receives only its authorized worklist.
13. **Review outcomes.** She reviews validated results, documents the clinical response and updates the follow-up plan.
14. **Complete the visit.** She closes the encounter according to hospital policy, records follow-up/referral/disposition and leaves the original signed record intact.

### Target workflow diagram

```mermaid
flowchart TD
    A[Doctor individual sign-in] --> B[Verify identity, profile and active privileges]
    B --> C[Assigned hospital / department worklist]
    C --> D[Open appointment or queue-linked patient]
    D --> E[Confirm patient identity]
    E --> F[Review authorized Patient Chart]
    F --> G[Consultation and assessment]
    G --> H[Approved diagnosis and care plan]
    H --> I[Draft electronic prescription]
    I --> J[Doctor reviews and signs]
    J --> K[Pharmacy work queue]
    K --> L[Pharmacist validates and dispenses]
    H --> M[Diagnostic orders]
    M --> N[Lab / Radiology worklist and validated result]
    L --> O[Doctor reviews status and follows up]
    N --> O
    O --> P[Close encounter and preserve signed history]
```

### Account, profile and privilege relationship

```mermaid
flowchart TD
    A[OIDC identity: issuer + subject] --> B[HeapCare UserIdentity]
    B --> C[TenantMembership]
    C --> D[Role assignment and organization scope]
    C --> E[Verified staff/provider profile link]
    E --> F[Credential evidence review]
    F --> G[Hospital-specific clinical privilege]
    D --> H[Authorization decision]
    G --> H
    H --> I[Permitted doctor workspace action]
    I --> J[Audit actor, hospital, department, resource and outcome]
```

## 6. Electronic prescription lifecycle

### Prescription header and item content

The exact fields require clinical and pharmacy approval. The target should support, as applicable:
- Patient registration, encounter, hospital, department and prescriber references.
- Approved medicine identifier, generic/brand label as governed by the catalogue, formulation and strength.
- Prescriber-entered dose, route, frequency, duration, quantity and patient instructions.
- Approved conditional/PRN instructions and limits where applicable.
- Start date/time and any policy-approved end date.
- Pharmacy destination and hand-off correlation.
- Prescriber identity, active privilege snapshot, signature timestamp and prescription version.

A catalogue item does not itself authorize a prescription. The doctor chooses and confirms the order. HeapCare must not auto-select a medicine, calculate a dose, infer allergy status or silently substitute products. Any interaction/allergy warnings require approved clinical data and governance; a warning is not a diagnosis or autonomous decision.

### Lifecycle and correction rules

| Lifecycle | Meaning |
|---|---|
| Draft | Editable only by an authorized prescriber within the allowed encounter state |
| Signed | Immutable, attributed clinical instruction |
| Cancelled | A signed prescription is cancelled with actor, reason, time and preserved original |
| Reissued / superseding version | A new prescription linked to the cancelled/superseded version |
| Sent / acknowledged | Pharmacy hand-off was accepted by the receiving workflow |
| Partially dispensed | Pharmacy records a partial fulfilment |
| Dispensed | Pharmacy records fulfilment completion |
| Rejected / unable to fulfil | Pharmacy records a reason and routes the issue back to an authorized workflow |

The exact statuses may be refined, but authoring/signing and pharmacy fulfilment must remain separate state machines. A pharmacy user cannot rewrite the prescriber's signed order. A doctor cannot rewrite dispensing history.

### Prescription hand-off

```mermaid
sequenceDiagram
    participant D as Doctor
    participant H as HeapCare Clinical
    participant P as Pharmacy
    participant A as Audit
    D->>H: Create and review prescription
    D->>H: Sign with active clinical privilege
    H->>A: Persist actor and metadata audit
    H->>P: Publish idempotent signed prescription reference
    P-->>H: Accepted / rejected / pending
    P->>P: Pharmacist validation and dispense event
    P-->>H: Dispense status and reference
    H-->>D: Permission-scoped status for follow-up
```

### Keep three responsibilities separate
1. **Prescribing:** doctor creates and signs the medication instruction.
2. **Dispensing:** pharmacist validates and supplies the medicine, recording batch/quantity/partial fulfilment/return as applicable.
3. **Administration:** nurse or other separately authorized caregiver records actual administration in a future MAR workflow.

A signed prescription is not proof that a medicine was dispensed or administered.

## 7. Proposed permission and scope model

Proposed capabilities (names are illustrative until the permission catalogue is reviewed):
- Clinical patient-chart section reads, each independently scoped.
- Encounter create/read/update/sign/amend/close.
- Diagnosis selection and clinical-order creation.
- Prescription create, review, sign, cancel/reissue and read.
- Approved results read and follow-up actions.
- Credential/privilege administration kept separate from clinical care.

Authorization must validate the authenticated issuer/subject, active identity, active tenant/membership, the specific role assignment granting the permission, that assignment's own hospital/department scope, resource ownership, active credential/privilege and workflow state. Permissions from one assignment must never borrow the scope of another.

No implicit clinical grant is made to PlatformOperator, TenantAdmin, HospitalAdmin, PatientRegistrar, FacilityManager, FacilityViewer, cashier or auditor. The existing ClinicalUser encounter grants do not imply prescribing permission.

## 8. Exception and recovery scenarios

- **Expired or revoked privilege:** deny new clinical signing/prescribing; explain the restriction without leaking credential evidence.
- **Identity/profile mismatch:** stop the clinical action and route to authorized administration; never guess by name/email.
- **Patient identity mismatch:** stop and correct the registration/encounter through a governed workflow before continuing.
- **No active medicine catalogue item:** do not permit free-text substitution to bypass policy; route to catalogue administration.
- **Prescription sent twice:** idempotency prevents duplicate pharmacy tasks.
- **Pharmacy cannot fulfil:** pharmacist records rejection/partial fulfilment and reason; the doctor reviews and makes any clinical change.
- **Signed prescription correction:** cancel/reissue with reason and complete lineage; never overwrite.
- **Missing/uncertain allergy or medication history:** show the source/status clearly; do not infer “none”.
- **External pharmacy/LIS unavailable:** persist safe pending state and reconcile; do not report a successful hand-off before acknowledgement.
- **Audit persistence failure:** roll back the protected business mutation where the transaction design requires atomic audit.

## 9. Security, privacy and clinical safety acceptance

- Individual identity; no shared doctor login.
- Identity linking by validated issuer + subject; email is routing metadata, never the identity key.
- Credential evidence is restricted; minimize stored personal information and use secure evidence references.
- Clinical privileges are approved, effective-dated, hospital/service-specific and revocable.
- Patient Chart tabs have independent permissions. Billing permission does not imply clinical access; clinical permission does not imply billing authority.
- Queue rows may remain token-only. Patient identity is resolved only on authorized clinical context.
- Signed notes and prescriptions are immutable; corrections preserve lineage.
- Pharmacy and nursing workflows cannot be used as alternate paths to modify a prescription.
- All clinical reads and material writes have metadata-only audit attribution.
- No patient names, clinical text, prescription instructions, tokens or secrets in general logs, traces or metric labels.
- Synthetic data only in CI and public screenshots.
- Qualified clinical, security, privacy/legal and pilot-hospital reviews precede real-patient activation. This document is not a compliance certification.

## 10. Delivery sequence and repositories

| Work package | Repository | Tracker |
|---|---|---|
| Product decisions, role matrix and workflow acceptance | HeapCare.Doc | [#245](https://github.com/HeapCare/HeapCare.Doc/issues/245) |
| Identity/profile link, credential/privilege contract, prescription API and audit | HeapCare.Api | [#179](https://github.com/HeapCare/HeapCare.Api/issues/179) |
| Doctor dashboard, Patient Chart and prescription authoring/signing UX | HeapCare.Web | [#121](https://github.com/HeapCare/HeapCare.Web/issues/121) |
| Real-Keycloak, PostgreSQL and browser end-to-end acceptance | HeapCare.Local | [#57](https://github.com/HeapCare/HeapCare.Local/issues/57) |
| Pharmacy validation, dispensing, stock and returns | HeapCare.Api / HeapCare.Web | Subsequent pharmacy work package after prescription contract approval |

Dependencies:
1. Approve product/clinical responsibility matrix and credential/privilege policy.
2. Agree identity/profile link and authorization contracts.
3. Implement API data model, audit and immutable prescription lifecycle.
4. Build the doctor workspace and approved medication catalogue interaction.
5. Integrate pharmacy hand-off and its independent fulfilment lifecycle.
6. Validate real-Keycloak identities, negative role/scope cases and complete synthetic browser journey.
7. Obtain hospital/clinical, security/privacy and manual accessibility sign-off.

## 11. Definition of done

The doctor workflow is complete only when the approved doctor can sign in individually, is linked to the correct verified profile and active hospital-specific privilege, can complete the synthetic appointment/queue → patient identity confirmation → chart → encounter → signed prescription → pharmacy hand-off → follow-up workflow, and all negative scope/role/expiry/revocation, immutability, audit, migration, recovery and accessibility tests pass.

A green build or an OPD note-signing screen alone is not completion.
