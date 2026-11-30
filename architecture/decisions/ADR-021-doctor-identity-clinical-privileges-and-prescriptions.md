# ADR-021: Doctor identity, clinical privileges and electronic prescriptions

- **Status:** Proposed — product and clinical workflow baseline; no runtime prescribing permission is approved by this ADR.
- **Date:** 2026-11-30
- **Decision owners:** HeapCare Product & Engineering, pilot-hospital medical administration, clinicians, pharmacy, nursing, privacy and security reviewers.
- **Related:** ADR-013 (staff/provider profile boundaries), ADR-015 (OPD encounter and clinical documentation boundaries), ADR-020 (identity, membership and scoped role assignments), HeapCare.Doc issue #245.
- **Workflow:** [Doctor login, consultation and electronic-prescribing workflow](../../product/workflows/doctor-login-consultation-and-prescribing.md).

## 1. Context and current state

HeapCare currently has OIDC/Keycloak authentication, persisted tenant memberships/roles/scopes and an OPD encounter workflow. The current ClinicalUser role can read its scoped operational queue, confirm the patient identity linked to an encounter, and create/resume, draft, sign, close and append-only amend an OPD encounter.

The current implementation does not establish that the person is a verified doctor:
- Staff/provider profiles are separate business records; profile-to-login identity linking is not implemented.
- Provider designation is descriptive metadata, not credential verification or clinical privilege.
- There is no hospital-specific credential/privilege lifecycle.
- Prescription authoring/signing, medication catalogue integration, pharmacy hand-off/dispensing and MAR are not implemented.
- Diagnosis catalogues, structured clinical orders and longitudinal Patient Chart workflows remain planned/gated.

The present ClinicalUser grants must not be interpreted as prescribing privileges. No existing role receives new clinical permissions through this ADR.

## 2. Decision intent

The target doctor experience separates and explicitly links six concepts:
1. External authenticated identity (validated OIDC issuer + subject).
2. HeapCare UserIdentity.
3. Tenant membership and its independently scoped role assignments.
4. Tenant-owned staff/provider profile.
5. Verified credential evidence.
6. Effective-dated hospital/department/service-specific clinical privilege.

A designation string, email match, staff profile, tenant membership or generic ClinicalUser role alone cannot grant prescribing authority.

## 3. Proposed identity and clinical privilege model

### 3.1 Identity-to-profile linking
- Bind external identity by validated issuer + subject, not email.
- Link a single human identity to the correct tenant-owned staff/provider profile through a restricted, attributable workflow.
- Require verified identity and approval; retain before/after audit.
- Do not merge identities or staff profiles based only on name, email or designation.

### 3.2 Credential evidence
- Keep credential evidence and documents behind restricted access and secure storage; normal staff APIs and telemetry expose only approved minimal metadata.
- Record verification source, outcome, reviewer, timestamp, expiry/review date and secure evidence reference according to hospital policy.
- Exact professional registration/credential sources and applicable rules require qualified review; this ADR does not certify a credential or legal eligibility.

### 3.3 Clinical privilege
- Privileges are explicit for tenant, hospital, department/service and action class, with effective dates and status.
- Actions may include consultation, note signing, diagnosis entry, prescribing and specific order classes, but only after the hospital approves the matrix.
- Expired, suspended, revoked or mismatched privileges deny new protected actions.
- Historical signed records remain preserved; their visibility follows independent authorization and retention policy.

### 3.4 Role and permission design
- Keep human-facing job templates such as Doctor, Nurse, Pharmacist and Diagnostic Specialist distinct from authorization evaluation.
- Decide whether Doctor is a system role or a permission template only after the role matrix is reviewed.
- Every authorization evaluation must use permission and scope from the same active role assignment and validate the target clinical privilege.
- TenantAdmin, PlatformOperator and HospitalAdmin do not gain clinical chart or prescribing access by virtue of organization administration.
- Existing ClinicalUser encounter permissions remain as currently implemented until an explicitly reviewed migration changes them.

## 4. Proposed prescribing domain

A prescription is a distinct clinical artifact linked to patient registration, encounter, tenant, hospital, department, prescriber identity/profile and the privilege that authorized signing.

- Draft prescriptions may be edited only by an authorized prescriber under the approved encounter lifecycle.
- A signed prescription is immutable.
- A signed prescription correction is handled through a reasoned cancellation/reissue or a separately approved amendment model that preserves the original.
- Prescription items use an approved medicine catalogue and only hospital-approved fields (for example medicine/form/strength, dose, route, frequency, duration, quantity and instructions).
- The doctor chooses and confirms each item. The product must not autonomously diagnose, prescribe, calculate a dose or select a medicine.
- Signing records the authenticated actor, privilege context, time, encounter and version.
- Pharmacy hand-off is idempotent and has its own acceptance/fulfilment state. Pharmacy personnel cannot rewrite the signed prescription.
- Dispensing and nursing administration are independent workflows. A prescription does not prove dispense or administration.

Catalogue ownership, mandatory prescription fields, substitution rules, warning policy, cancellation reasons, retention and applicable clinical/legal requirements require qualified hospital approval.

## 5. Clinical workflow boundaries

- The doctor opens a patient only through an authorized appointment, queue, encounter or approved chart path and confirms identity.
- Patient Chart sections (clinical history, allergies, medications, observations, appointments/visits, results and billing) have independent permissions.
- Clinical encounter, prescription, diagnostic-order, pharmacy-dispense and nursing-MAR state machines remain separate.
- Queue display may remain token-only; clinical identity is resolved on an authorized encounter.
- No general patient search or cross-hospital access is implied by having a doctor account.
- Clinical reads and mutations are audited with safe metadata only; no patient or prescription content is copied into general telemetry.

## 6. Migration and implementation guardrails

1. Add identity/profile/credential/privilege structures additively; preserve existing identities, memberships, role assignments and effective permission outcomes.
2. Inventory all authorization consumers; do not create a second independent authorization resolver.
3. Add proposed permissions as non-assignable/unganted until the hospital matrix and scope policy are approved.
4. Preserve compatibility adapters and legacy columns until the API, Web and Local consumers migrate and rollback is verified.
5. Use PostgreSQL fresh-install and populated-upgrade rehearsal, model-drift, concurrency, audit-rollback and same-assignment scope tests.
6. Keep clinical evidence references and prescription payloads out of logs, traces, metric labels and public screenshots.
7. Use synthetic data only in CI and E2E evidence.

## 7. Required acceptance

- Individual OIDC identity links to the correct staff/provider profile using verified issuer + subject.
- Credential review and clinical privilege are separately attributable and effective-dated.
- Privilege expiry/revocation prevents new signing/prescribing.
- Same doctor can have different hospital/department privileges without cross-scope leakage.
- Doctor completes the approved synthetic queue → chart → encounter → signed prescription → pharmacy hand-off workflow.
- Prescription signing and correction preserve immutable history and audit lineage.
- Pharmacy fulfilment is distinct from prescribing; MAR remains a separate nursing capability.
- All forbidden roles/scopes are denied at the API and integration layers.
- PostgreSQL migrations, API/Web/Local E2E, audit rollback, accessibility and clinical-owner sign-off pass.

Until the acceptance evidence and approvals exist, this ADR remains a target design and does not authorize production clinical use.
