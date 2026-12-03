# HeapCare — role-first information architecture and workflow blueprints

**Status:** Design baseline for UX epic [HeapCare.Doc #274](https://github.com/HeapCare/HeapCare.Doc/issues/274); proposed for product and hospital validation before broad UI implementation  
**Date:** 2026-12-03  
**Parent scope:** [Enterprise master roadmap](../enterprise-master-roadmap.md) and its complete 40-module catalogue  
**Related design:** [Enterprise experience uplift](enterprise-experience-uplift.md), [UI reference wireframes](enterprise-ui-reference-wireframes.md), [experience quality bar](experience-quality-bar.md), [first-time-user validation protocol](first-time-user-usability-validation-protocol.md)  
**Related workflows:** [Reception and clinical UX](../workflows/reception-and-clinical-workspace-ux.md), [Appointments and queue](../workflows/appointments-and-queue.md), [OPD-to-IPD continuity](../workflows/opd-to-ipd-patient-care-continuity.md), [OPD billing](../workflows/opd-billing-foundation.md)

> This document is an information-architecture and interaction proposal. It is not a clinical protocol, hospital policy, permission grant, or claim that every shown future workflow is implemented. A screen or task must only be enabled when its API contract, effective permission, resource scope, and acceptance evidence exist.

## 1. Outcome and design decision

HeapCare should feel like one hospital operating environment organised around **the work a person needs to complete**, not a set of unrelated modules. After sign-in, a staff member should be able to answer four questions without coaching:

1. Which tenant, hospital and department am I working in?
2. What work can I perform in this context?
3. What is the next safe action for the task or patient currently in front of me?
4. Who or what receives the work after I complete this step?

The proposed direction is to keep the existing authenticated shell and permission-filtered module groups, then strengthen the entry point into a **role-and-capability-aware “My work” landing**. The landing should combine only existing, authorized actions and API-backed work queues. It must not manufacture counts, promise unavailable modules, or treat the primary role label as an authorization decision.

This is an incremental UX layer over the approved 40-module scope. It does not narrow, replace, or silently defer that scope.

## 2. Current-state walkthrough — repository baseline

The following observations were checked against the current `HeapCare.Web` mainline at the time of this design.

### 2.1 What is already in place

- The application shell has a visible tenant, hospital and department context panel. The selected department is also shown in the context tags when available.
- The primary navigation is already grouped and filtered by effective permissions:
  - **Patient journey:** Reception, Patient registration, Appointments and Queue.
  - **Clinical care:** Clinical workspace and IPD admissions.
  - **Hospital operations:** Overview, Billing and Facilities.
  - **Administration:** Staff, MRN policy, Memberships, and Roles & permissions.
  - **Platform:** Tenant lifecycle for a platform operator.
- The UI combines legacy membership grants with active, in-date, correctly scoped role assignments to decide which navigation capabilities to show. This is a presentation decision only; the API remains the authorization boundary.
- The Overview has role guidance, start actions, operational summaries where the relevant API permits them, and hospital setup checks.
- Patient workspace shortcuts can keep up to five recently selected patients available across Reception, Appointment Booking and Queue. They are in-memory only, contain display names rather than clinical data, and are cleared when the identity or relevant tenant/hospital/department/permission context changes.
- Clinical work remains a separate workspace. The Reception shortcuts do not grant chart access, clinical identity confirmation, signing, prescribing or admission authority.

### 2.2 Friction and risks to validate

| Observation | Why it matters | Design response |
|---|---|---|
| The navigation still presents several module names before explaining the job each module helps complete. | A first-time receptionist or administrator must infer the sequence from labels. | Put task-oriented actions and the next workflow stage on the landing page; retain module navigation as the stable secondary route. |
| The initial workspace is selected by a small set of primary-role rules, then an allowed-section fallback order. | Custom roles and users with multiple scoped assignments may land on a technically accessible but non-obvious page. | Resolve the landing from effective capabilities and task availability; use the role code only as a non-authoritative preference. |
| Overview guidance is a short static message per primary role. | It helps orientation but cannot explain a live task, blocker, owner or hand-off. | Add contextual “Continue work” and “Next step” guidance only where an API-backed state supports it. |
| The patient journey is distributed across Reception, Appointments and Queue. | Staff can lose the relationship between patient selection, booking, check-in and queue hand-off. | Provide a visible patient/visit workflow strip within the operational context, without broadening clinical visibility. |
| Global department context and workflow-level department choices can both appear. | Staff may be unsure which department is authoritative for the next API action. | Make the active scope explicit; any workflow-specific override must update or clearly explain the effective context. |
| The shell exposes different modules according to permission, but does not itself explain why an unavailable task is absent. | A user may mistake a permission boundary for a missing feature or a broken application. | Provide a neutral “Access not assigned” explanation only when a user enters an intended route or asks for access; do not expose unauthorized records or controls. |
| Some proposed enterprise journeys (pharmacy, diagnostics, nursing/MAR and full IPD care) are not yet complete, approved, or integrated. | A polished placeholder could falsely imply that the hospital can safely run the workflow. | Show these only after feature-specific APIs, authorization, policy decisions and end-to-end acceptance are complete. |

### 2.3 Current landing behaviour to replace incrementally

The existing `resolveDefaultWorkspaceSection` helper gives a preferred destination to several built-in role codes (for example PatientRegistrar, ClinicalUser, HospitalAdmin, FacilityManager and FacilityViewer). If no rule applies, it falls back to the first permitted section. This is useful as a navigation preference, but it is not a task model and should not become a permission system.

The new entry experience should:
- use the **effective permission set for the selected tenant/hospital/department**;
- account for valid, effective-dated role assignments, not just the primary role string;
- display only actions and data whose contracts exist and are authorized;
- fall back safely to the first permitted workspace when no task hub is available;
- preserve deep links and avoid silently changing the user's selected tenant or hospital.

## 3. Target information architecture

### 3.1 Navigation model

Keep the existing group pattern, but use task language for group and link names. The exact labels should be confirmed in first-time-user sessions.

| Proposed group | User-facing entry | Existing capability / route | Visibility rule |
|---|---|---|---|
| **My work** | My work / Today's work | Evolve the existing Overview entry; no new business permission should be implied | Render only action cards and summaries allowed by current effective permissions and available APIs. |
| **Patient journey** | Patient desk | Reception and patient search | `patient.read` and relevant hospital scope |
|  | Register a patient | Patient registration | `patient.register` plus duplicate-review capability and existing API checks |
|  | Appointments | Appointment booking and management | Relevant `appointment.*` / `availability.*` permissions |
|  | Arrival queue | Queue | Relevant `queue.*` permissions and the selected department scope |
| **Clinical care** | Clinical worklist | Clinical workspace | `encounter.read` and separate encounter/identity/clinical-privilege checks |
|  | Admission decisions | IPD admissions | Only the approved `inpatient.*` permissions for the exact hospital scope |
| **Hospital operations** | Billing and payments | Billing workspace | `billing.invoice.*` / payment permissions; financial data stays out of Reception and clinical summaries |
|  | Facility and beds | Facilities and implemented IPD bed functions | Facility/IPD permission and workflow availability; bed placement remains distinct from admission approval |
|  | Staff and providers | Staff management | Relevant staff permissions; staff administration does not imply clinical privileges |
| **Administration** | Access and roles | Memberships and Roles & permissions | Membership and role-definition permissions with the appropriate scope |
|  | Patient identifiers | MRN policy | Identifier-policy permissions and selected hospital |
| **Platform** | Tenant lifecycle | Platform tenant management | Explicit platform-operator authorization only |

`My work` is the proposed entry point, not an instruction to build a universal dashboard full of speculative metrics. For users without any eligible summary endpoint, it may show a minimal set of authorized start actions and an explanation of the active context. If no workspace module is assigned, keep the existing no-access state.

### 3.2 Shared shell

~~~text
┌──────────────────────────────────────────────────────────────────────────────────────┐
│ HEAPCARE       Tenant: Hospital Group ▼   Hospital: Main Hospital ▼  Department ▼    │
│                                Signed-in staff                         Sign out       │
├───────────────────────┬──────────────────────────────────────────────────────────────┤
│ MY WORK               │ My work                                                      │
│                       │ Main Hospital  /  General Medicine                            │
│ PATIENT JOURNEY       │                                                              │
│  Patient desk         │ [Primary task]               [Secondary task]                 │
│  Register a patient   │ [Continue a visit]            [Review today's queue]          │
│  Appointments         │                                                              │
│  Arrival queue        │ Needs your action                                               │
│ CLINICAL CARE         │ ┌──────────────────────────────────────────────────────────┐ │
│  Clinical worklist    │ │ Task / patient-safe reference / current state / owner   │ │
│  Admission decisions  │ │ Clear next action                         [Open task]   │ │
│ HOSPITAL OPERATIONS   │ └──────────────────────────────────────────────────────────┘ │
│  Billing and payments │                                                              │
│  Facility and beds    │ Recent work (only when available and authorized)              │
│ ADMINISTRATION        │                                                              │
│  Staff and providers  │ Setup or access guidance (only when relevant)                 │
│  Access and roles     │                                                              │
│  Patient identifiers  │                                                              │
└───────────────────────┴──────────────────────────────────────────────────────────────┘
~~~

**Shell behaviour**
- The active tenant, hospital and department stay visible and unambiguous.
- The context selector remains the source of truth for scope. A local workflow selector must either update that context or be visibly labelled as a scoped filter that does not change authorization.
- The page title, selected navigation item, task state and primary action use consistent wording.
- A context change clears patient-bound in-memory work as required by the existing security lifecycle.
- Groups may collapse, but the active group must be expanded and the current destination must remain perceivable to keyboard and screen-reader users.
- Keep Platform as a separate control plane. Platform actions must not be mixed with hospital operations.

## 4. Role and capability entry patterns

The labels below describe common job patterns, not a new fixed role catalogue. HeapCare supports scoped and additional role assignments; the effective permissions and API policies determine what is actually available.

| Job pattern | First landing emphasis | Primary tasks | Guardrail |
|---|---|---|---|
| Reception / Patient Registrar | Patient desk | Find a patient, complete permitted registration, arrange an appointment or walk-in, check in, locate queue status | No clinical note, prescribing, admission approval or unrestricted financial data |
| Doctor / Clinical user | Clinical worklist | Review assigned/waiting work, confirm patient identity, open the permitted chart, complete the supported encounter and disposition | Chart access, signing, prescribing and admission request are separate permission/privilege checks |
| Admission coordinator | Admission decisions | Review a linked request, understand its source encounter and decision state, take an authorized decision, then handle bed placement as a separate step | No automatic admission from an OPD recommendation; no bed placement before the approved admission state |
| Cashier / Billing operator | Billing and payments | Find an eligible visit, issue or resume an invoice, record an allowed payment, retrieve receipt/payment history | No clinical note or prescription content; immutable invoice/payment rules remain API-enforced |
| Hospital administrator | Hospital readiness | Identify setup gaps, find staff/provider administration and membership/role configuration | Administrative role does not imply clinical privilege or unrestricted patient access |
| Facility manager / viewer | Facility and beds | Review or update facility structures according to read/write permissions and scope | Viewer actions remain read-only; bed-state actions need their own IPD permissions |
| Platform operator | Platform tenant lifecycle | Provision and administer tenant lifecycle functions | Separate control plane; never infer hospital access from platform status |

A person may have more than one job pattern. The landing should present a small, stable set of primary actions based on the effective permission intersection and current task data; it must not force the user into a single mutually exclusive role.

### 4.1 Task card contract

Every dynamic task card must have a consistent information hierarchy:

1. **Task title:** user language, not an internal route or permission code.
2. **Current state:** only a status returned by the source API (for example Waiting, Booked, Issued, Pending decision).
3. **Context:** hospital and department as needed; patient identity only when the user has the corresponding permission and the screen requires it.
4. **Why it needs attention:** a short factual explanation grounded in server data.
5. **Next action:** one primary action that the current user can perform.
6. **Owner / hand-off:** show the next responsible team only when the workflow contract supplies it.

Use explicit states: loading, ready, no work, blocked by missing context, forbidden, conflict, not found and service unavailable. A failed query must never be presented as a zero count or an empty queue.

## 5. End-to-end workflow blueprints

### 5.1 Reception — patient arrival and routing

~~~mermaid
flowchart TD
  A[Open Patient desk] --> B[Search within selected hospital]
  B --> C{Patient result?}
  C -->|One verified candidate| D[Confirm intended patient and hospital registration]
  C -->|No result| E[Start permitted registration]
  C -->|Possible duplicates| F[Review candidates; do not merge automatically]
  E --> G[Create patient master and hospital registration as separate governed steps]
  F --> D
  D --> H{Visit path}
  G --> H
  H -->|Appointment| I[Choose department, provider, date and available slot]
  H -->|Walk-in| J[Choose permitted department and register arrival]
  I --> K[Booking confirmation]
  J --> L[Queue entry]
  K --> M[Check in on arrival]
  M --> L
  L --> N[Show queue token and current queue state]
  N --> O[Hand off to the next authorized team]
~~~

**Screen responsibilities**
- Search and result selection are the first task. Do not begin with a long registration form.
- Explain whether the patient has an active registration at the selected hospital. A tenant-level patient record is not automatically a hospital registration.
- Keep duplicate review separate from record creation; never auto-merge based on demographic similarity.
- Make Appointment and Walk-in visibly different paths.
- Show the department, provider, appointment local time/time zone and booking outcome before the user leaves the booking step.
- On check-in, show the queue token and the actual API-backed queue state. Do not present check-in as an appointment completion.
- The current patient-workspace shortcuts can preserve task continuity between Reception, Appointments and Queue. They must remain session-only, capped, name-only and cleared on context changes. They do not open Clinical Chart.

### 5.2 Doctor — consultation and disposition

~~~mermaid
flowchart TD
  A[Open Clinical worklist] --> B[Review assigned or waiting work]
  B --> C[Select permitted queue/encounter]
  C --> D[Confirm patient identity]
  D --> E[Open permitted Patient Chart]
  E --> F[Review relevant history and alerts]
  F --> G[Continue or create supported encounter]
  G --> H[Save draft]
  H --> I[Complete structured diagnosis and plan when supported]
  I --> J{Authorized disposition}
  J -->|Outpatient plan| K[Sign prescription or encounter when separately privileged]
  J -->|Admission requested| L[Create governed admission request]
  J -->|Follow-up| M[Record supported follow-up plan]
  K --> N[Close or hand off work]
  L --> N
  M --> N
~~~

**Safety and UX rules**
- The Clinical worklist must use a real API-backed work source; do not fabricate assigned patients or counts.
- Patient identity confirmation remains explicit before chart access.
- Keep draft, signed, amended, cancelled and closed states visually distinct.
- Signing, prescribing and admission requests require their separate authorization and clinical privilege checks. A ClinicalUser label alone must never authorize them.
- If a required clinical privilege, identity proof or patient registration is missing, state what is missing and stop the action safely.
- Do not present pharmacy fulfilment, diagnostics, nursing/MAR or other planned modules as completed work until their own governed workflows pass end-to-end acceptance.

### 5.3 Admission coordinator — request to IPD episode

~~~mermaid
flowchart TD
  A[Open Admission decisions] --> B[Review pending linked request]
  B --> C[Verify source encounter and hospital registration]
  C --> D{Authorized decision}
  D -->|Reject| E[Record decision and reason]
  D -->|Approve| F[Create or confirm admission episode]
  F --> G[Review bed readiness and availability]
  G --> H{Authorized placement}
  H -->|Available and permitted| I[Place patient in bed]
  H -->|No suitable bed| J[Keep placement pending; escalate using hospital policy]
  I --> K[Show current IPD location and next responsible team]
~~~

Admission approval and bed placement are distinct operations. The UI must preserve their separate actors, permissions, audit events and states. A doctor recommendation must not silently create an admission or assign a bed. The actual hospital policy for admission decisions, bed readiness, isolation, transfers and escalation remains a required product/hospital decision.

### 5.4 Cashier — visit-linked billing

~~~mermaid
flowchart TD
  A[Open Billing and payments] --> B[Find eligible visit]
  B --> C[Retrieve existing invoice if present]
  C --> D{Invoice state}
  D -->|Not issued| E[Select approved service items]
  E --> F[Review server-calculated invoice]
  F --> G[Issue invoice]
  D -->|Issued or partially paid| H[Resume invoice]
  G --> I[Record an allowed payment]
  H --> I
  I --> J[Show server-confirmed settlement state]
  J --> K[Open payment history and receipt]
  K --> L[Print or reprint receipt]
~~~

Billing screens must use the existing immutable invoice snapshot and append-only payment ledger. The UI must distinguish Issued, PartiallyPaid and Paid, show outstanding balance, and display a receipt only after the payment record exists. Tax, discounts, refunds, credit notes, payer/insurance and statutory invoice compliance remain gated by approved policy and implemented APIs. Clinical notes and prescriptions do not belong in the cashier workspace.

### 5.5 Hospital administrator — readiness and governance

~~~mermaid
flowchart TD
  A[Open My work] --> B[Review hospital readiness]
  B --> C[See verified setup checks and unresolved gaps]
  C --> D[Open facility structure]
  C --> E[Open staff and provider directory]
  C --> F[Open membership and role configuration]
  C --> G[Open patient identifier policy]
  E --> H[Review staff profile and assignment]
  F --> I[Review scoped memberships and effective permissions]
  I --> J[Request or assign only approved non-clinical capabilities]
  H --> K[Clinical privileges handled through separate approved governance]
~~~

Setup checks must state what was actually verified, which API supplied the result and what action is allowed. Do not label an unqueried setup item “complete”. Staff profile, provider assignment, account membership and clinical privileges are separate concepts with separate owners and approval evidence.

## 6. Screen blueprints

These are layout blueprints, not final pixels. Use real field labels and status text from the current API contracts when a screen is implemented.

### 6.1 My work

~~~text
┌──────────────────────────────────────────────────────────────────────────────────────┐
│ MY WORK                                             Main Hospital · General Medicine  │
│ Your available tasks are based on this membership and active department.              │
├──────────────────────────────────────────────────────────────────────────────────────┤
│ START A TASK                                                                          │
│ [Find patient]   [Register patient]*   [Book appointment]*   [Open my worklist]*      │
│ *Only shown when the relevant permissions and workflows are available.                 │
├──────────────────────────────────────────────────────────────────────────────────────┤
│ NEEDS YOUR ACTION                                                                     │
│ ┌──────────────────────────────────────────────────────────────────────────────────┐ │
│ │ Task / queue / request     Current state       Why it needs attention   [Open]   │ │
│ │ Task / queue / request     Current state       Next responsible team     [Open]   │ │
│ └──────────────────────────────────────────────────────────────────────────────────┘ │
│ RECENTLY CONTINUED                                                                    │
│ [Existing permitted task]       [Existing permitted task]                             │
│                                                                                      │
│ HOSPITAL SETUP (authorized administrators only)                                      │
│ [Verified check] [Needs action] [Not verified — retry]                                │
└──────────────────────────────────────────────────────────────────────────────────────┘
~~~

### 6.2 Patient desk

~~~text
┌──────────────────────────────────────────────────────────────────────────────────────┐
│ PATIENT DESK                                  Main Hospital · General Medicine         │
├──────────────────────────────────────────────────────────────────────────────────────┤
│ Find a patient                                                                        │
│ [Name / approved identifier _________________________________] [Search]               │
│ [Register a patient]*   [Review possible duplicates]*                                 │
├──────────────────────────────────────────────────────────────────────────────────────┤
│ SEARCH RESULTS                                                                       │
│ Patient-safe display   Hospital registration   Match status      [Open]              │
├──────────────────────────────────────────────────────────────────────────────────────┤
│ SELECTED PATIENT — permitted operational view only                                   │
│ [Patient workspace shortcut]                                                         │
│ 1 Find / verify  →  2 Arrange visit  →  3 Check in  →  4 Queue hand-off               │
│ [Book appointment]*                                      [Register walk-in]*           │
│                                                                                      │
│ ARRIVAL / QUEUE STATE — display only when supplied by the API                        │
└──────────────────────────────────────────────────────────────────────────────────────┘
~~~

### 6.3 Clinical workspace

~~~text
┌──────────────────────────────────────────────────────────────────────────────────────┐
│ CLINICAL WORKLIST                                   Department · authenticated clinician│
├─────────────────────────────┬────────────────────────────────────────────────────────┤
│ MY PERMITTED WORK           │ PATIENT IDENTITY                                        │
│ [Queue item]                │ Explicit identity confirmation                         │
│ [Queue item]                │ Authorized identifiers only                             │
│ [Queue item]                ├────────────────────────────────────────────────────────┤
│                             │ PATIENT CHART                                           │
│                             │ History · Encounters · Reports (only where authorized) │
│                             ├────────────────────────────────────────────────────────┤
│                             │ CURRENT ENCOUNTER                                       │
│                             │ Notes / diagnosis / plan / orders as supported          │
│                             │ [Save draft] [Sign]* [Request admission]*               │
│                             │ *Each action needs its own permission/privilege check.  │
└─────────────────────────────┴────────────────────────────────────────────────────────┘
~~~

### 6.4 Admission decisions and beds

~~~text
┌──────────────────────────────────────────────────────────────────────────────────────┐
│ ADMISSION DECISIONS                                  Main Hospital · IPD               │
├──────────────────────────────────────────────────────────────────────────────────────┤
│ REQUESTS NEEDING REVIEW                                                              │
│ Source encounter | Requested service | Request state | Decision owner | [Review]     │
├──────────────────────────────────────────────────────────────────────────────────────┤
│ SELECTED REQUEST                                                                     │
│ Source and patient identity context | Decision evidence | Audit trail                 │
│ [Approve]*  [Reject with reason]*                                                     │
├──────────────────────────────────────────────────────────────────────────────────────┤
│ BED PLACEMENT — separate step after authorized admission                             │
│ Readiness | permitted bed options | placement state | [Place]*                        │
└──────────────────────────────────────────────────────────────────────────────────────┘
~~~

### 6.5 Billing and payments

~~~text
┌──────────────────────────────────────────────────────────────────────────────────────┐
│ BILLING AND PAYMENTS                                   Main Hospital · OPD             │
├──────────────────────────────────────────────────────────────────────────────────────┤
│ ELIGIBLE VISITS                                                                       │
│ Visit reference | Patient-safe identity | Invoice state | Outstanding | [Open]       │
├──────────────────────────────────────────────────────────────────────────────────────┤
│ INVOICE                                                                              │
│ Service item | Quantity | Server-calculated amount                                   │
│ Subtotal                                      Amount paid        Balance               │
│ [Issue invoice]*                             [Record payment]*                         │
├──────────────────────────────────────────────────────────────────────────────────────┤
│ PAYMENT HISTORY                                                                       │
│ Receipt reference | Method | Amount | Time | [View / print]                           │
└──────────────────────────────────────────────────────────────────────────────────────┘
~~~

## 7. Interaction, context and data rules

1. **Permissions first.** The shell may use effective permissions to determine visibility and navigation, but the API authorizes every read and mutation independently. Never infer permissions from a role name, job title or visible button.
2. **Scope is explicit.** Show the selected tenant, hospital and department. Department-scoped APIs must receive the exact active department. A change of scope invalidates dependent patient, appointment, queue, clinical and admission context as defined by each workflow.
3. **Patient identity is purpose-bound.** Use the minimum identity needed for the current task. Patient workspace shortcuts do not replace identity confirmation for Clinical Chart. Do not place patient names, MRNs, DOB, contact details or clinical content in URLs, browser storage, general telemetry or public views.
4. **Do not collapse workflow records.** Patient master, hospital registration, appointment, queue entry, OPD encounter, admission request, IPD episode, bed placement, invoice and payment remain separate linked records with their own lifecycles.
5. **Do not fake progress.** A task state or count must come from an authorized API response. An unavailable query is an error/unknown state, never “0 tasks”. Planned functionality must not appear as actionable.
6. **One primary action.** Each task surface should offer one clear next action. Destructive, financial and clinical actions need explicit confirmation and server-confirmed outcomes.
7. **Recoverable states.** Preserve safe non-sensitive form inputs after validation errors; explain conflicts and how to recover; do not retry mutations automatically unless the API supports idempotency.
8. **Auditability.** Show the result and relevant reference for consequential actions. Do not expose audit details to roles without explicit audit permission.

## 8. Accessibility and responsive acceptance

- All navigation groups, task cards, selectors, patient results, tabs and dialogs are keyboard operable with a visible focus indicator.
- The active page and expanded navigation group are exposed semantically; focus remains predictable after route changes and dialogs.
- Every input has a persistent label; errors are associated with the corresponding field and announced without relying only on color.
- Status chips include text. Loading, empty, blocked, forbidden, conflict and error states are distinguishable to assistive technology.
- Patient names, timestamps, amounts and queue tokens use readable order and stable tabular alignment.
- At tablet and narrow widths, the context controls and primary action remain discoverable; tables may convert into labelled cards where needed. Core workflows must not require horizontal scrolling.
- Respect zoom/reflow, reduced-motion preferences, high contrast and WCAG 2.2 AA target contrast.
- Validate actual keyboard, screen reader, contrast and reflow behaviour; automated axe/browser smoke is not a substitute for manual review.

## 9. Delivery sequence for UX epic #274

| Increment | Deliverable | Exit gate |
|---|---|---|
| **UX-0 — Baseline and IA** | This document; observed-current-state inventory; navigation and role-task map | Product owner and representative hospital reviewers confirm task names, responsibility boundaries and policy questions |
| **UX-1 — Shell and My work prototype** | Clickable or thin implementation prototype using only existing permission and API contracts | First-time users can identify where they are, their active scope and the first permitted action without coaching |
| **UX-2 — Reception journey** | Patient lookup/registration, appointment vs walk-in, check-in and queue hand-off | Synthetic Reception task passes with no unsafe duplicate, scope or identity behaviour |
| **UX-3 — Clinical work journey** | Worklist, explicit identity confirmation, permitted chart, encounter and disposition | Positive and negative clinical-privilege tests pass; qualified hospital clinical review completed |
| **UX-4 — Admission and billing hand-offs** | Admission request/decision/bed-placement separation and visit-linked billing | API, finance, hospital and operational policy gates pass; no cross-domain data leakage |
| **UX-5 — Administration and facility governance** | Readiness, staff/provider, membership/role and facility journeys | Admin can find setup actions without being given clinical authority; viewer remains read-only |
| **UX-6 — Validation and hardening** | Moderated sessions, accessibility review, responsive evidence and defect closure | Protocol below passes for each implemented role; unresolved safety blockers remain release-blocking |

Parallel implementation is allowed only when a screen's API, permission matrix, state transitions and relevant workflow policy are stable. Do not begin a broad shell rewrite while the IA and first-time task language remain unvalidated.

## 10. First-time-user acceptance

Use the existing [first-time-user usability validation protocol](first-time-user-usability-validation-protocol.md); do not replace moderated sessions with automated browser tests.

**Minimum acceptance for each implemented job pattern**
- A new user can state the active tenant, hospital and department correctly.
- The user can find the first permitted task without being told an internal module name.
- The user completes the supported task without facilitator direction.
- The user can explain the resulting state and name the next responsible team/action.
- The user does not attempt an unauthorized, clinically unsafe or financially invalid action.
- The user can recover from a seeded no-result, conflict, forbidden or service-error state.
- The user can complete the core route by keyboard and at the target tablet viewport.

Use the protocol's recommended 3–5 participants per role for a qualitative validation round; use one or two only for early formative feedback and label that evidence accordingly. Nursing, pharmacy and diagnostics are not testable roles until their end-to-end capabilities and synthetic identities exist.

Record task success, time-on-task, navigation detours, wrong turns, help requests, errors, state comprehension and participant confidence. Record safety and permission failures separately; any unsafe path is a blocker regardless of the overall completion rate.

## 11. Decisions required before visual sign-off

1. Confirm the everyday hospital language for “Patient desk”, “Arrival queue”, “Clinical worklist”, “Admission decisions” and “My work”.
2. Confirm who owns admission review, admission approval and bed placement at the pilot hospital; do not assume these are the same person.
3. Confirm the cashier's exact read, issue, payment, receipt and refund permissions and which tasks require dual control.
4. Confirm which setup checks the Hospital Administrator is accountable for and which require a separate facility/clinical/finance authority.
5. Confirm whether a user with multiple scoped memberships should be asked to choose an active work context or shown a combined task hub; the design must not merge patient data across scopes.
6. Confirm tablet form factor, minimum supported viewport, browser matrix and assistive-technology baseline for the hospital pilot.

## 12. Evidence and implementation checklist

Before each UI PR:
- [ ] Link the implemented screen to one role/task journey in this document.
- [ ] Link every action to an API contract and exact permission/scope requirement.
- [ ] Document loading, empty, validation, forbidden, conflict and service-error states.
- [ ] Add positive and negative tests for permission and context changes.
- [ ] Verify patient data remains out of URLs, persistent browser storage and general telemetry.
- [ ] Capture sanitized screenshots at desktop and tablet widths using synthetic records only.
- [ ] Run unit/component, browser, real-Keycloak and relevant API integration acceptance.
- [ ] Update the master feature register and this workflow design when behaviour or scope changes.
- [ ] Obtain hospital/product validation for policy-dependent clinical, IPD and financial steps.

## 13. Repository references used for this walkthrough

- `HeapCare.Web/src/app/App.tsx` — current shell, permission-filtered navigation, context selector and workspace routing.
- `HeapCare.Web/src/app/workspaceSelection.ts` — effective permission aggregation and default landing preference.
- `HeapCare.Web/src/features/overview/HospitalOverview.tsx` and `overviewRoleGuidance.ts` — current overview actions, role guidance and setup checks.
- `HeapCare.Web/src/features/reception/PatientWorkspaceTabs.tsx` — session-only patient continuity shortcuts.
- `HeapCare.Doc/product/workflows/` — patient registration, appointments/queue, clinical consultation, OPD billing, admission and tenant administration workflows.
- `HeapCare.Doc/product/design/first-time-user-usability-validation-protocol.md` — moderated task validation and privacy-safe evidence protocol.
