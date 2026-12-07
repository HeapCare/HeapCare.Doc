# ADR-022: Structured diagnosis and terminology governance

- **Status:** Real terminology remains Proposed and gated. Product-owner direction approved 2026-12-07 for synthetic-only Development/CI fixtures; no real code system, diagnosis permission or production workflow is approved.
- **Date:** 2026-12-02
- **Decision owners:** Pilot-hospital medical administration and designated clinical terminology owner, with HeapCare Product & Engineering, privacy/security and records-governance reviewers.
- **Related:** ADR-015 (OPD encounter and clinical documentation boundaries), ADR-021 (doctor identity, clinical privileges and prescriptions), HeapCare.Doc #245 (doctor journey), HeapCare.Api #179 (clinical API work), HeapCare.Web #121 (doctor workspace), HeapCare.Local #57 (real-Keycloak acceptance), and feature HC-M05-005.
- **Master roadmap:** P0-B — structured diagnosis capture and encounter-linked terminology.

> **Approval boundary:** This document proposes a bounded design and lists decisions for the pilot hospital. It is not a clinical guideline, a terminology licence, a coding standard selection, a diagnosis catalogue, a legal opinion or production approval. Do not seed diagnosis codes, enable diagnosis write permissions, or expose a diagnosis-entry workflow until the required owners approve the decisions in this ADR.

## 1. Context

HeapCare has an OPD encounter lifecycle with a clinician-authored narrative note, patient identity confirmation, server-enforced encounter scope, verified-clinician signing privilege, immutable signed notes and attributed amendments. Historical signed/closed notes can be read under a minimized, permission-scoped API.

Structured diagnosis is not implemented in the current mainline. There is no diagnosis catalogue, terminology search contract, encounter-diagnosis persistence model, diagnosis write API or diagnosis picker in the Clinical Workspace. ADR-015 explicitly excluded coded diagnosis catalogues from the initial OPD note increment.

The master feature register identifies HC-M05-005 as the next P0-B feature, but requires terminology source/version, local display and alias rules, primary/secondary semantics, diagnosis status, signing/audit, correction and role/scope decisions before implementation.

The objective of this ADR is to prevent a superficially simple diagnosis dropdown from creating ungoverned clinical data, licensing risk, ambiguous coding, mutable signed records or broader patient access.

## 2. Scope and non-goals

### In scope

- A hospital-approved terminology catalogue and its versioned releases.
- Encounter-linked diagnosis selection by an authorized clinician.
- Clear distinction between the catalogue concept, the clinician's selection and the immutable diagnosis snapshot stored with a signed encounter.
- Explicit lifecycle, authorship, audit, correction and access-control rules.
- Search, localization, aliases, deprecation and upgrade behaviour.
- Technical and clinical acceptance needed before the first production-capable implementation.

### Out of scope

- Autonomous diagnosis, differential generation, risk scoring, triage, treatment advice or clinical decision support.
- Inferring a diagnosis from free-text notes, symptoms, observations, prescriptions, billing items or previous encounters.
- AI-generated, suggested, ranked or preselected diagnoses.
- Automatic selection of a code based on department, specialty, age, sex, clinician role or common usage.
- A general patient problem list, longitudinal problem registry, billing diagnosis automation, insurance coding, external exchange or population-health reporting. These require separate feature decisions.
- Real-patient activation, regulatory/conformance claims or clinical policy approval.

## 3. Decisions required before implementation

The following are deliberately open. The implementation team must record an accepted value, evidence, approver and effective date for each item before enabling the corresponding capability.

| ID | Decision | Required owner / evidence | Not decided by this ADR |
|---|---|---|---|
| D1 | Authoritative terminology source, code system URI, release/version and jurisdictional use | Hospital medical/terminology owner; licensing and provenance review | ICD-10, ICD-11, SNOMED CT, local catalogue or any other source |
| D2 | Permitted use, redistribution, storage, display and search of the selected terminology | Licence/contract owner and legal review where required | Any licence entitlement or public redistribution right |
| D3 | Hospital-local labels, translations, synonyms, abbreviations and alias maintenance | Clinical terminology owner and localization reviewer | Local-language strings or clinical equivalence |
| D4 | Primary/secondary diagnosis meaning and cardinality per encounter | Medical administration and clinical representatives | Whether one primary is mandatory, optional or specialty-dependent |
| D5 | Diagnosis clinical status and permitted transitions | Medical administration and records governance | Provisional, confirmed, ruled-out, entered-in-error or other status values |
| D6 | Encounter timing and signing rules, including whether diagnosis is mandatory to sign | Medical administration and clinical representatives | Requiredness, backdating, encounter closure or sign-off behaviour |
| D7 | Authoring, reading, signing, correction and amendment permissions | Hospital role/scope owner and security reviewer | New permission codes, role grants or delegated authorities |
| D8 | Historical display, inactive concepts, replacement mappings and retained snapshots | Clinical terminology owner and records governance | Automatic replacement or rewriting of historical records |
| D9 | Retention, export, audit review and lawful use of coded diagnoses | Privacy/legal and hospital records owner | Retention periods, statutory reporting or legal basis |

A decision log must link every accepted value to an approved source/version and named hospital owner. An unanswered decision remains a delivery gate; it must not be filled by an engineering assumption.


## 3A. Product-owner direction — synthetic Development/CI fixtures only (7 December 2026)

The product owner approves synthetic fixture catalogues for engineering, automated tests and non-production UX demonstrations while the real terminology and licensing decision remains open.

- Fixture records must be unmistakably synthetic, for example SYN-DX-0001 and Synthetic test concept 0001. Do not copy real ICD, SNOMED CT or other clinical codes, descriptions, aliases or terminology content into fixtures.
- Every fixture screen and dataset must display SYNTHETIC — NOT A VALID CLINICAL DIAGNOSIS. Fixture selections must never be represented as clinical diagnoses or attached to real patient records.
- Fixture catalogues may load only in explicit Development/Test environments. Application startup/configuration validation must fail if the fixture provider is selected in Staging or Production.
- CI and browser tests use deterministic synthetic records only. No real patient data, copied hospital records or personal health information is permitted.
- No real terminology source is selected by this decision. ICD-10, ICD-11 and SNOMED CT remain candidates only; do not choose, import, redistribute or deploy any until the designated Terminology Owner confirms source, release/version, jurisdiction, licence and permitted use.
- The Terminology Owner is currently unassigned. This is not a blocker for synthetic engineering work; it remains a hard gate for real catalogues and clinical use.
- No diagnosis suggestions, inference, ranking, default selection, coding advice or treatment decision support is authorized. The clinician remains the decision-maker when a separately approved clinical workflow exists.

This product-owner direction authorizes development fixtures only. It does not approve clinical semantics, real terminology, clinical privileges, production data or patient-care use.

## 4. Proposed terminology catalogue boundary

If approved, the catalogue should be an explicitly versioned, read-only source for clinician selection. It must not become a free-form source of inferred diagnoses.

A release should carry, at minimum, the provenance necessary to reproduce what the clinician saw:

- canonical code-system URI or stable source identifier;
- release/version identifier and source publication/effective date;
- import or synchronization timestamp and provenance reference;
- licence/usage classification and the approved hospital scope;
- release state (for example, draft, approved, active, superseded or withdrawn), with approved transition rules.

A concept record should preserve the source concept identifier/code and canonical display as supplied by the approved source. Any hospital-local display, translation, synonym or alias must be stored as a separately governed label with locale, owner, source, review state and effective period. A local alias must not silently change the meaning of the source concept.

The catalogue must distinguish active, inactive and deprecated concepts. Search must not silently substitute a replacement for an inactive concept. A replacement mapping may be displayed only when the terminology owner approves the mapping and its meaning; the clinician must make a new explicit selection. Historical encounter diagnoses must continue to render their original stored code-system, release and display snapshot even after a catalogue update.

No production data or code list may be imported until source/version, licence, permitted use, provenance and hospital approval are recorded. CI and browser acceptance must use non-clinical synthetic fixtures, not a fabricated list presented as a real clinical catalogue.

## 5. Proposed clinician workflow

Subject to the decisions in Section 3:

1. The clinician opens an authorized, patient-identity-confirmed OPD encounter in its existing tenant, hospital and department context.
2. The Clinical Workspace displays a clearly labelled **Diagnoses** section and identifies the catalogue source and release used for selection.
3. The clinician searches the approved catalogue. Search results show enough source and display information to distinguish concepts; exact matching, alias matching and locale behaviour follow the approved search policy.
4. The application returns candidate concepts only. It does not select one, infer one from the note, reorder by presumed clinical likelihood or create a diagnosis when the user saves the note.
5. The clinician explicitly selects a concept, reviews the canonical display and any approved local label, chooses only the approved diagnosis role/status fields, and confirms the entry.
6. The selected diagnosis is saved as encounter-bound draft data with its source/version and audit attribution. It is not a patient-wide problem-list entry unless a separately approved workflow creates one.
7. At encounter signing, the API validates the caller's current authorization and clinical privilege and atomically signs the encounter and the approved diagnosis snapshot according to D6. The system must not report a successful sign if the required record/audit writes fail.
8. After signing, the original diagnosis snapshot is immutable. Any correction follows a separately approved, attributable amendment/retraction workflow. It never overwrites the original code or display.
9. The workspace explains empty, loading, no-results, unavailable-catalogue, inactive-concept, permission-denied, validation and save/sign failure states. A missing catalogue or network failure must not be represented as “no diagnosis”.

No free-text “other” value, locally invented code, mandatory default, or default primary diagnosis is allowed unless explicitly approved in the decision log.

## 6. Encounter data and lifecycle boundary

The diagnosis belongs to the OPD encounter, not to the appointment, queue item, patient master, invoice, prescription or admission request. It must retain the existing links to tenant, hospital, department, patient registration and encounter. A single encounter may contain one or more diagnoses only as permitted by the approved cardinality decision.

A candidate persisted diagnosis snapshot should preserve:

- stable diagnosis record identifier;
- tenant, hospital, department, patient-registration and encounter references;
- code-system identifier/URI, source release/version and concept code;
- canonical source display as selected, plus separately governed local label/locale if used;
- approved encounter role (for example primary/secondary) and approved clinical status;
- source-concept effective/selection time where applicable;
- creating and signing actor identity (validated OIDC issuer + subject), timestamps and encounter signing/version reference;
- correction/retraction lineage without overwriting the original.

The exact table/entity names, aggregate boundaries and indexes remain an implementation decision after D1–D9. Use additive migrations and tenant-aware composite foreign keys consistent with existing clinical ownership. Do not duplicate the terminology master as editable hospital data or store an unversioned text label as the only representation.

The design must distinguish three separate concepts:

- **Catalogue lifecycle:** whether a concept is available for new selection in a particular release.
- **Encounter diagnosis status:** the clinician-approved state of that diagnosis for this encounter.
- **Encounter lifecycle:** InProgress, Signed, Closed or Cancelled as currently defined.

Changing a catalogue release must not mutate an existing encounter diagnosis. Changing an encounter status must not imply clinical confirmation or refutation unless the hospital-approved diagnosis lifecycle explicitly says so.

## 7. Authorization, patient identity and scope

The browser is not an authorization boundary. The API must validate every search, read, create, update, sign and correction request.

The first implementation must preserve the current clinical security model:

- Resolve the authenticated actor from the validated OIDC issuer and subject; never use an email address, display name or caller-supplied staff identifier as the identity key.
- Require an active tenant membership and an active role assignment whose permission and organization scope authorize the same target operation. Do not combine a permission from one assignment with a hospital/department scope from another.
- Validate tenant, hospital, department, patient registration, encounter and any selected catalogue release as one bounded resource context. Cross-tenant, cross-hospital and unauthorized-department access must fail closed.
- Keep patient identity resolution behind the existing patient-identity permission and explicit identity-confirmation UX. Queue access or a diagnosis permission must not independently reveal a patient's name or identity.
- Use the shared clinical privilege authorization service for clinician-protected actions where applicable. The hospital must decide whether diagnosis authoring/signing is covered by the existing encounter signing privilege or requires a distinct, approved clinical capability.
- Do not grant diagnosis permissions or clinical capabilities to baseline roles through this ADR. Any proposed permission codes remain non-assignable/ungranted until the hospital approves the role matrix and the authorization migration is reviewed.
- A read-only terminology search must not reveal patient records or privileged catalogue content outside the approved hospital/licence scope.

If a caller loses patient identity or encounter permission, the Web workspace clears diagnosis details from memory along with other patient-bound context. Server authorization remains authoritative even when the UI hides a panel.

## 8. Audit, privacy and telemetry

Audit diagnosis search and clinical mutations according to the approved access/audit policy. At minimum, the protected audit record should capture the authenticated actor, tenant/hospital/department, encounter resource reference, action, outcome, timestamp and correlation identifier.

General logs, traces, metrics, exception messages and browser telemetry must not contain:

- patient name, registration number or contact details;
- narrative note or assessment text;
- diagnosis display text, diagnosis code or search query;
- access/refresh tokens or credential evidence.

Where the audit store requires a link to the diagnosis record, use the protected resource identifier and metadata; do not duplicate clinical content into ordinary telemetry. Define audit-reader permissions and retention separately. Use synthetic records in tests, logs and screenshots.

## 9. API and UI contract sketch (provisional)

The following is a contract shape for review, not an approved endpoint or permission design.

### Terminology search

A hospital-scoped, read-only search should accept:

- query text (bounded length; normalized safely);
- optional approved code-system/release selector;
- approved locale;
- active-concept filter fixed to the approved default;
- bounded page size and cursor/page token.

The response should include only selectable concept candidates from the approved release: code-system URI, release/version, concept code, canonical display, approved locale label/aliases and concept lifecycle state. It must not include an inferred diagnosis, recommended rank or write-capable identifier for another hospital's catalogue.

### Encounter diagnosis operations

A proposed encounter-nested contract may expose list and draft mutation operations under the hospital-scoped OPD encounter resource. Exact verbs, routes, DTOs and policy names must be decided in API design. Every operation must bind to the existing encounter and its patient registration; clients must not supply trusted tenant, patient, clinician or signing identity fields.

The Web client must treat selected diagnosis as user-authored clinical content. It must send the selected source concept identifier/version, approved role/status and a concurrency token; it must not submit free-text display as a substitute for source identity. Search is advisory catalogue retrieval only and never mutates an encounter.

## 10. Acceptance and test matrix

No diagnosis capability is complete until all applicable layers pass on exact recorded SHAs.

| Area | Required acceptance |
|---|---|
| Terminology provenance | Approved source, URI, release/version and licence metadata are reproducible; unknown/unapproved sources cannot be activated |
| Search | Exact, alias and locale behaviour matches the approved policy; bounded inputs/paging; inactive/deprecated concepts are not silently selected |
| Explicit selection | No diagnosis is created from free text, note content, AI, search ranking, defaults or prior encounters; user must explicitly confirm a catalogue concept |
| Encounter binding | Diagnosis cannot be attached to a different patient, tenant, hospital, department or encounter |
| Assignment scope | Same active role assignment must grant the operation and its scope; no permission/scope borrowing across assignments |
| Clinical privilege | Unauthorized, unverified, expired, suspended or revoked actors cannot perform protected signing/correction |
| Lifecycle | Draft/sign/cancel/close rules match the approved decision; signed diagnosis snapshots are immutable |
| Corrections | Reason, actor, time and lineage are preserved; original signed values remain available to authorized readers |
| Concurrency | Competing updates/sign operations do not create duplicate primaries or partially signed encounter state, subject to approved cardinality |
| Persistence | Fresh install, populated upgrade, model snapshot, migration reapplication, rollback and PostgreSQL constraints pass |
| Audit atomicity | Required audit and business writes are transactionally consistent; failure injection proves no partial protected mutation |
| Privacy | API errors, logs, traces, metrics, browser telemetry and screenshots contain no diagnosis/patient payload or tokens |
| Browser | Keyboard operation, screen-reader labels, search result announcements, no-results/error states and stale-context clearing pass |
| Integrated acceptance | Real-Keycloak negative/positive role and scope scenarios, PostgreSQL integration and Web E2E pass on exact API/Web/Local refs |

## 11. Explicit implementation gates

Implementation may begin only after the following minimum decisions are recorded:

1. D1–D3: terminology source, version, permitted use/licensing, provenance and local display/alias policy.
2. D4–D6: diagnosis role/cardinality, clinical status, encounter-signing and correction semantics.
3. D7: an approved role/scope/clinical-privilege matrix, with no default-role permission expansion.
4. D8–D9: inactive concept, historical display, retention, audit and privacy requirements.

A first Development-only increment may implement fixture-backed catalogue search and encounter-bound synthetic draft-selection demonstrations, isolated from patient data and production configuration. Real diagnosis persistence/signing/correction and patient-care workflows remain blocked until D1–D9 and required clinical/security gates are approved. Production activation additionally requires hospital clinical-owner, privacy/security and records-governance sign-off, manual accessibility/usability acceptance and exact Local real-Keycloak/PostgreSQL integration evidence.

## 12. Consequences and unresolved questions

### Positive consequences

- Prevents code-system selection and licence assumptions from being embedded in application code.
- Preserves the clinician as the sole decision-maker and maintains the boundary between narrative note, encounter diagnosis, prescription and patient-wide problem list.
- Provides a reproducible historical record when catalogues change.
- Reuses the existing identity, organization-scope, privilege, immutable-signature and audit architecture.

### Costs and open questions

- The pilot hospital must nominate a terminology owner and provide an approved, licensable source and release.
- Localization and local alias governance need named maintainers and review cadence.
- Clinical policy must define diagnosis role/status, signing and correction before database constraints and API semantics can be finalized.
- Diagnosis coding for billing, insurance, statutory reporting or interoperability may require a different approved mapping; it is not inferred by this ADR.
- The product team must decide how catalogue releases are deployed and rolled back without changing historical encounter meaning.

**Current decision:** Proposed only. No diagnosis codes have been selected or seeded. No new diagnosis permissions are granted.