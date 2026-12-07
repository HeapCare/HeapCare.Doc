
# HeapCare Solo Development and Release-Safety Operating Model

**Approved by product owner:** 7 December 2026  
**Operating mode:** Product-owner-led development with AI-assisted engineering; no external hospital participants or named clinical approvers are currently available.  
**Purpose:** Maintain high engineering quality without pretending internal design decisions are hospital clinical validation or regulatory approval.

## 1. Roles and decision authority

- **Product owner:** makes product-scope, architecture-target, non-clinical workflow and data-minimization decisions.
- **AI engineering partner:** assists with architecture, implementation, tests, code review, threat modeling, documentation and release evidence. It is not an independent reviewer, physician, hospital approver, privacy officer, auditor or legal authority.
- **Unappointed roles:** medical administration approver, IPD/admissions owner, nursing owner, pharmacy owner, finance owner, terminology owner and independent security/privacy reviewer. Do not invent names or claim their approval.

## 2. Decision classes

Every decision and feature must be labelled as one of:
1. **Product-owner approved:** scope and target behavior accepted for the product.
2. **Engineering verified:** implementation passes source review, tests, migrations, security checks and integration acceptance on exact commits.
3. **Clinical/operational validation pending:** a qualified hospital owner has not validated the actual care or operational workflow.
4. **Production approval pending:** privacy/security, legal/licensing, accessibility, resilience, hospital UAT and operational ownership are not signed off.

A feature can be Product-owner approved and Engineering verified while remaining unavailable for real patient care. Never collapse these statuses into one Complete label.

## 3. Data and environment policy

- Use synthetic data only in development, CI and demonstrations. Never use real patient, staff or hospital records copied from production.
- Use generated identities and fake contact details that cannot route messages to real people. Never commit secrets, credentials, access tokens or private keys.
- Clinical fixtures must be visibly marked SYNTHETIC — NOT FOR CLINICAL USE and use synthetic identifiers/content, not copied licensed terminology.
- Production and staging configurations must reject Development-only fixture providers and demo accounts.
- Screenshots, traces, metrics and logs must not contain patient identity, clinical text, credentials or secrets.

## 4. Clinical and financial safety boundaries during solo development

Until qualified hospital validation is available:
- Doctor identity, credential and privilege features may be built as policy-neutral foundations and synthetic demonstrations; no clinical permission or real clinician privilege is activated.
- Diagnosis catalogues may use only synthetic fixtures; no real code system or clinical terminology is selected or distributed.
- Prescription and pharmacy journeys may be tested with synthetic records and fake hand-off endpoints; no real prescription is sent, dispensed or represented as clinically verified.
- IPD admission, bed, transfer, cancellation and discharge journeys may be simulated with synthetic data; all live IPD permissions remain fail-closed.
- Nursing assessments, observations, orders and MAR remain simulation-only until the role matrix and workflow are approved.
- Billing remains limited to existing approved technical behavior. No new patient-identity, ledger, payment, refund, statutory invoice or reconciliation capability is granted by implication.
- Never generate, recommend or automatically infer a diagnosis, medicine, dosage, treatment or clinical disposition.

## 5. Quality gates for every implementation slice

- Trace requirements to a stable feature ID and decision record.
- Keep endpoints thin; enforce authorization server-side, on the same active assignment as its resource scope.
- Deny by default; test both positive and negative scopes, including sibling Hospitals and cross-Tenant cases.
- Preserve audit atomicity, immutability, concurrency/idempotency and safe error behavior.
- Use PostgreSQL integration/migration tests where persistence changes; verify fresh install, upgrade and reapplication.
- Run Web unit/build/browser/cross-browser checks and Local real-Keycloak/PostgreSQL integrated acceptance as appropriate.
- Record exact PR-head and post-merge mainline evidence; do not claim a test passed if the run is missing or only partly completed.
- Review changes in a separate reasoning pass, but describe this honestly as AI-assisted review, not independent human approval.
- Keep main-branch protection status unverified until a repository administrator confirms actual rules.

## 6. Release levels

| Level | Meaning | Permitted use |
|---|---|---|
| Development / CI | Synthetic data, fixture catalogues, mocks and automated tests | Engineering and demonstration only |
| Internal sandbox | Isolated test tenant with synthetic users/data and non-production identity provider | Internal product evaluation; no real patient care |
| Pilot-ready candidate | Feature complete technically with exact CI, security, accessibility and operational evidence | Await hospital owners and formal pilot approval; not a live-care release |
| Production-approved | Qualified clinical/operations, finance, privacy/security, licensing, accessibility and operational approvals; real-world validation and support ownership | Only explicitly approved capabilities |

## 7. Current open external gates

No external person needs to join the current engineering phase. The following remain unassigned approval roles for any later real-patient or production activation: medical administration, IPD/admissions, nursing, pharmacy, finance, terminology/licensing, privacy/security and independent accessibility. Their absence does not block synthetic engineering; it does block claims of clinical validation and production readiness.
