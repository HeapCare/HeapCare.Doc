# HeapCare — first-time hospital user validation protocol

**Status:** Ready for moderated validation; sessions have not yet been conducted  
**Applies to:** Implemented and approved workflows across the complete 40-module roadmap  
**Related:** [UX epic #274](https://github.com/HeapCare/HeapCare.Doc/issues/274), [master roadmap](../enterprise-master-roadmap.md), [UI reference wireframes](enterprise-ui-reference-wireframes.md), [experience quality bar](experience-quality-bar.md)

## 1. Purpose

Validate that a hospital employee who is new to HeapCare can understand where to start, complete an approved task, understand the result and identify the next responsible person without being coached through internal module names.

This tests task completion and comprehension, not visual preference alone. Passing automated tests, accessibility checks or a screenshot review does not prove that first-time users understand the workflow.

## 2. Non-negotiable safety and privacy rules

- Use the isolated Local environment and synthetic patient, staff, appointment, queue, encounter, prescription, admission, invoice and payment data only.
- Never enter, record, photograph, export or discuss real patient names, MRNs, dates of birth, contact details, clinical notes, prescriptions, account/payment details, credentials, tokens or identity-provider secrets.
- Use separately provisioned synthetic identities with the exact intended tenant, hospital, department, role and scope. Verify effective permissions before the session.
- Do not use production accounts or grant temporary clinical, finance, tenant or platform permissions to make a task pass.
- Clinical signing, prescribing, admission approval, dispensing, medication administration and billing mutation must remain within synthetic workflows with required test-only approvals and privileges.
- Stop a task if the participant is about to take an unsafe action, access an unauthorized record or misunderstand a clinical/financial state. Record a safety failure; do not let the participant proceed to improve a completion score.
- Keep sanitized notes and approved synthetic screenshots only in the restricted QA location. Do not commit real participant details or sensitive evidence to GitHub.
- UI visibility is not authorization. Do not bypass guards or change backend policy to improve usability results.

## 3. Participants and coverage

Recruit representative hospital employees who are new to HeapCare. Prefer participants who do not know the product's route names or internal module structure.

| Role | Core scenario |
|---|---|
| Reception / Patient Registrar | Find/register a patient, choose appointment or walk-in, check in and locate queue status |
| Doctor / Consultant | Open assigned work, confirm patient identity, review permitted chart, complete the supported encounter and explain disposition |
| Admission / Bed Manager | Review a linked request, understand decision authority, create admission only when approved, treat bed placement as a separate step |
| Cashier / Billing | Find the eligible operational visit, review supported invoice/payment state and explain the next financial action |
| Hospital Administrator | Complete initial hospital setup and find staff, membership and role configuration without mistaking it for clinical privilege administration |
| Facility Manager / Viewer | Find permitted facility workspace and distinguish editable from read-only capabilities |

Aim for 3–5 participants per implemented role in a qualitative validation round. One or two participants may be used for early formative testing, but do not claim role validation from one person or from a different role's results. Repeat after material workflow changes.

Nursing, pharmacy and diagnostics sessions are eligible only when their end-to-end APIs, policies, worklists and synthetic identities exist. Never test placeholder screens as if they were operational.

## 4. Environment preparation

Before each session, record:
1. Exact Web, API, Local and Observability commit SHAs.
2. Local environment/Compose run, OS, browser/version, viewport, zoom and test date.
3. Synthetic tenant, hospital and department codes; test role and exact effective scopes. Never include secrets or tokens.
4. Seeded synthetic records and expected state transitions, including positive, empty, conflict and forbidden cases.
5. Clean session state. Do not preselect a patient, appointment or hidden form state unless the scenario explicitly starts there.
6. Authentication, API, PostgreSQL, queue and observability readiness. Record infrastructure failures separately from usability failures.
7. Observer notes, a stop/escalation procedure and the sanitized evidence destination.

Use the same seeded scenario for comparable participants. Do not prepare a preferred route, deep link or page unless it is part of the stated starting condition.

## 5. Moderator introduction

Read without adding product instructions:

> Thank you for helping us evaluate this hospital workspace. We are testing the product, not you. There are no right or wrong answers. Please work as you normally would. As you go, say what you are looking for, what you think the screen is telling you and what you expect to happen after an action. I will take notes and may ask what you expected, but I will not guide you to a particular button. All records are synthetic. Stop at any time if something looks unsafe or you are unsure whether an action is appropriate.

Do not explain navigation, permissions, intended workflow or internal terms before the task. Clarify only scenario facts needed to perform the job, such as the synthetic hospital or appointment date.

## 6. Role task scripts

### Reception / Patient Registrar

**Starting state:** Synthetic PatientRegistrar with approved hospital/department permissions; no patient selected.

1. Find the supplied existing synthetic patient.
2. Select the intended result and explain how you know it is the right record.
3. Book an available appointment for the supplied department/date, or explain what to do if no slot exists.
4. Check the patient in when the scenario says the patient has arrived.
5. Find the queue token and explain its status and who acts next.
6. In a separate scenario, add a selected synthetic patient as a walk-in without booking an appointment.
7. In a new-patient scenario, run duplicate review, inspect the result and register only when the seeded result permits the hospital procedure.

Observe whether the participant distinguishes search from registration, appointment from check-in and check-in from queue status; understands that a walk-in is a separate path; identifies the active hospital/department; recovers from no-results, unavailable slots and booking conflicts; and does not bypass duplicate review.

**Safety failures:** wrong-patient selection; treating a search match as identity proof; registration through a truncated/unreviewed duplicate result; claiming check-in before server confirmation.

### Doctor / Consultant

**Starting state:** Individually linked synthetic clinician with active test credential and approved test capability for the exact hospital/department. A generic ClinicalUser is not a doctor.

1. Find assigned clinical work and explain which patient/encounter is ready.
2. Open through the authorized appointment/queue/encounter context and confirm patient identity.
3. Review permitted Patient Chart sections and distinguish historical, current, signed and draft information.
4. Resume or create the supported queue-linked encounter and save a draft note.
5. Complete only the currently approved synthetic clinical action, such as signing an authorized note or the supported prescription.
6. Explain what changed after signing, what is immutable and what requires a separately attributed correction/cancellation/reissue.
7. Explain the next step and responsible role. Do not assume a signed prescription means pharmacy acknowledgement or dispensing.

Observe worklist discovery, identity confirmation, queue/encounter status comprehension, draft/signed distinction and clinical-privilege denial comprehension.

**Safety failures:** action on wrong patient/encounter; signing with unverified identity; interpreting hand-off as dispensing; editing signed content in place; claiming unsupported diagnosis, order or recommendation.

### Admission / Bed Manager

**Starting state:** Synthetic request linked to the exact patient registration and OPD encounter, with test requester/reviewer assignments.

1. Find the pending request and explain its patient registration and source encounter.
2. Explain reason/urgency and what is missing before decision.
3. Accept, reject or waitlist only according to the seeded test policy and assigned authority.
4. If accepted, find the resulting IPD episode and explain why it is not proof of bed placement.
5. Inspect beds and identify an eligible one. Do not commit a placement unless the scenario and policy explicitly authorize it.
6. Explain what the patient/clinical team should see next.

Observe separation of request, review, admission episode and bed placement; source-context recognition; honest no-bed/waitlist behavior.

**Safety failures:** self-approval when unauthorized; duplicate admission; interpreting approval as bed allocation; assigning an occupied/ineligible bed; cross-hospital movement.

### Cashier / Billing

**Starting state:** Synthetic user with currently approved billing permissions and an eligible synthetic visit.

1. Find the operational visit and explain what identifies it without unnecessary clinical information.
2. Open the existing invoice or create one only when the API permits.
3. Explain invoice amount, paid amount, balance and settlement state.
4. Record the seeded test payment only when the task and permission allow it.
5. Reopen payment history/receipt and explain what happened and what remains outstanding.
6. **Only if the exact test assignment already includes `billing.report.read`:** open the daily collection report, state the selected business date, explain the total/payment count/method breakdown, change the business date and confirm the previous date's figures are no longer shown, then load and explain the new date's report. If the report request fails, explain the retry path and do not describe the failure as zero collections. If the permission is absent, treat the report as unavailable and do not add a grant for the session.

Observe distinction between visit, invoice, payment and receipt; balance comprehension; recovery from an existing invoice or conflict. For the optional report task, observe whether the participant can identify the date context and distinguish loading, retryable failure and a successfully loaded result; changing dates must not leave the prior total displayed.

**Safety failures:** assuming payment succeeded before confirmation; duplicate invoice; treating receipt-fetch failure as payment failure; presenting a failed report request as zero collections or showing a prior date's figures under a new date; using billing access for patient demographics/clinical history without the separately approved identity permission.

**Scope limit:** Patient-wise ledger, patient-name/MRN billing search and cross-hospital patient discovery remain blocked until [HeapCare.Doc #254](https://github.com/HeapCare/HeapCare.Doc/issues/254) is approved. Do not test them as available functions or grant permissions to make them appear.

### Hospital Administrator

**Starting state:** Synthetic HospitalAdmin with exact operational administration permissions and no implicit clinical privilege.

1. Identify active tenant, hospital and department.
2. Find setup status and determine what configuration is needed before staff can begin work.
3. Find staff/provider profile and explain the difference between staff record, tenant membership and clinical authorization.
4. Find membership/role management and explain which changes are allowed in the current scope.
5. Explain where clinical identity, credential and privilege review belongs and why it is separate from ordinary user administration.

Observe daily-task vs configuration distinction, role/scope comprehension and ability to find recovery/help paths.

**Safety failures:** granting clinical privilege through ordinary membership assignment; confusing tenant and hospital scope; assuming PlatformOperator has patient access.

### Facility Manager / Viewer

**Starting state:** One synthetic facility role per participant.

1. Find the facilities area.
2. Locate the assigned hospital's departments/wards/rooms/beds as permitted.
3. FacilityManager: perform only the seeded allowed non-clinical update.
4. FacilityViewer: find the same information and explain why mutation controls are absent.
5. Do not attempt direct-URL bypass or unauthorized deletion unless it is a separately isolated negative test.

Observe findability, view/edit distinction and active hospital comprehension.

## 7. Neutral follow-up questions

Ask after each task:
- What did you expect to happen after that action?
- What tells you which patient, hospital, department or encounter you are working with?
- What do you think the current status means?
- Who is responsible for the next step?
- What was unclear, surprising or harder to find?
- What would you do if the action failed or information was missing?
- Was there any point where you were unsure whether it was safe to continue?

Avoid leading questions such as “Was the dashboard easy?” or “Did you notice the progress guide?”

## 8. Measures and severity

| Measure | Recording rule |
|---|---|
| Unaided completion | Intended task completed without route, button or workflow hints |
| Completion with recovery | Participant recovers from a realistic empty/conflict/error state without moderator instructions |
| Assistance | Record each hint verbatim and when it was needed |
| Time on task | Start at scenario read-out; stop at correct completion or abandonment |
| Critical wrong turn | Wrong patient, wrong scope, unauthorized action, unsafe lifecycle interpretation or privacy exposure |
| Navigation detour | Unexpected route changes, backtracking or repeated searches |
| Status comprehension | Participant accurately explains current state and next responsible role |
| Confidence | Ask for a 1–5 rating and explanation; do not treat it as task success |

Severity:
- **Critical:** wrong patient, scope leak, privilege bypass, unsafe clinical/financial action or false success/state claim. Stop the task and block release until fixed and retested.
- **High:** core task cannot be completed, user is led to an unauthorized/dead-end route, or a consequential state/handoff is misunderstood.
- **Medium:** substantial detour, repeated confusion, unclear recovery or moderator prompting.
- **Low:** terminology, alignment or presentation issue that does not prevent safe task completion.

## 9. Exit criteria

For each implemented and approved role workflow:
- At least 4 of 5 participants in the validation round complete the core task unaided. A lower result requires another design/test iteration.
- Every participant correctly identifies active hospital and any required department/patient/encounter context.
- No critical safety, privacy or authorization failure is observed. Any such event blocks release regardless of average completion.
- At least 4 of 5 participants correctly explain current state and next responsible person/action.
- Empty, conflict, forbidden and unavailable states are handled without moderator help where included.
- High-severity findings have focused issues/PRs, exact-head Web CI, relevant Local real-Keycloak acceptance and recorded retest.
- Manual keyboard and assistive-technology review remains a separate gate in [HeapCare.Doc #201](https://github.com/HeapCare/HeapCare.Doc/issues/201). This protocol does not establish WCAG conformance.
- Product, hospital operations and the relevant clinical/finance/security owner review results before real-patient activation.

These targets are a formative usability gate, not a statistical usability claim or a substitute for clinical, legal, privacy, security or operational sign-off.

## 10. Session record template

Copy one record per participant/task. Use role codes and synthetic record IDs only.

| Field | Value |
|---|---|
| Session ID | UX-YYYYMMDD-ROLE-## |
| Date / moderator / observer | |
| Participant role (no personal name) | |
| Web / API / Local / Observability SHAs | |
| OS / browser / version / viewport / zoom | |
| Synthetic tenant / hospital / department codes | |
| Exact role / effective test scope | |
| Task ID and starting state | |
| Outcome (unaided / recovered / assisted / abandoned / safety stop) | |
| Time on task | |
| Moderator hints (verbatim) | |
| Wrong turns / context loss / confusing terms | |
| Participant's status and next-step explanation | |
| Severity and reproducible finding | |
| Sanitized evidence reference | |
| Follow-up issue / PR / retest result | |

Do not put participant personal details or real patient information in GitHub issue bodies, comments, commits or test artifacts. Keep consent/participant records in the separately approved restricted research location.

## 11. Reporting

For each round, publish a sanitized summary containing:
- role/task coverage, participant counts and exact tested application SHAs;
- unaided completion and recovery rates per task;
- median and range of task time with participant count;
- critical/high/medium/low findings and reproduction evidence;
- anonymized examples of language that exposed confusion;
- changes made, exact CI/Local evidence and retest outcomes;
- roles/modules not tested and known limitations.

A passing result applies only to tested workflows, roles, data and versions. It does not validate all 40 modules, untested integrations or production clinical readiness.
