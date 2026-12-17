# HeapCare first-time-user moderated usability study

**Status:** Moderator protocol for non-production usability research  
**Version:** 1.0 | **Date:** 2026-12-16  
**Parent:** [Role-based UX epic — HeapCare.Doc #274](https://github.com/HeapCare/HeapCare.Doc/issues/274)  
**Related:** [Manual accessibility acceptance — HeapCare.Doc #201](https://github.com/HeapCare/HeapCare.Doc/issues/201)

This protocol helps a moderator observe whether a first-time hospital user can understand the available HeapCare workspace, identify the active context, complete an already-supported task and understand the result. It is a research aid, not a product specification, a clinical workflow approval, a permission decision or a WCAG conformance assessment.

## 1. Study goals

For each role and task that is currently available to the participant, observe whether they can:

1. Identify where to start without being told the internal module name.
2. Understand the active tenant, hospital, department and patient/encounter context relevant to the task.
3. Find the next appropriate action and understand why it is available or unavailable.
4. Complete the task without losing or confusing context.
5. Recognize the resulting status, hand-off and next step.
6. Recover from a validation error, empty state or unavailable action without unsafe workarounds.

The study should reveal navigation and comprehension problems. Do not coach participants into successful completion and do not treat a successful automated test as evidence that a human user understands the workflow.

## 2. Non-negotiable boundaries

- Run sessions only against an isolated Development/Test environment with synthetic accounts, tenants, hospitals, staff and patients. Do not use production or live patient data.
- Never record, photograph, transcribe or copy real patient identifiers, MRNs, contact details, diagnoses, prescriptions, notes, payment data, credentials, tokens or secrets.
- Do not ask participants to make a diagnosis, select treatment, recommend medication, approve a clinical decision or enter real clinical content.
- Do not grant a role, permission, clinical privilege or scope to make a task possible. Use only the participant's pre-existing, owner-approved test persona and effective assignments.
- Do not infer that a visible button, navigation item or successful UI action grants server authorization. Do not bypass an API denial.
- Do not test cross-hospital patient sharing, inherited FacilitySite access, IPD requester/reviewer activation, bed reservation/override, diagnosis catalogue use, billing patient identity/ledger access, or other undecided policy. Mark these as **Not run — approval/persona unavailable** where relevant.
- Billing research is limited to the approved, identity-minimized worklist and existing capabilities. Do not open or infer patient-wise ledgers, reveal patient identity, create a payment, issue a refund or change a financial record for this study.
- An IPD/admission task may run only when the hospital/product owners have approved the exact role, scope and policy and an authorized synthetic test persona already exists. Otherwise, do not seed or grant access; record the task as blocked.
- Moderated usability sessions do not replace the manual keyboard, screen-reader, native operating-system, contrast, zoom/reflow and qualified review in #201.

## 3. Participants and session design

Recruit representative staff who are new to HeapCare or have not previously been guided through the task being tested. Record the participant's job function and prior familiarity in broad, non-identifying terms; do not collect unnecessary personal or employment information.

Run separate sessions for each available role/task. Do not let one participant watch another participant complete the same scenario before their own session. A session can cover one primary task and one short recovery task. Allow approximately 45–60 minutes, including the introduction and debrief; stop earlier when fatigue or discomfort appears.

Suggested role coverage:

| Role / task family | Scenario to test | Safety and availability condition |
| --- | --- | --- |
| PlatformOperator | Locate the correct tenant-administration workspace and explain the path for provisioning the first tenant administrator. Use a disposable test tenant only when an end-to-end test flow and non-delivering invitation sink are configured. | Do not send an invitation to a real address or create production tenants. If safe test provisioning is unavailable, use an inspect-only navigation task and record the limitation. |
| HospitalAdmin | Find the hospital setup area, identify the current hospital/department context and locate the next setup task for the synthetic environment. | Create or change only disposable synthetic setup records in an isolated tenant. Do not alter shared or production configuration. |
| FacilityManager | Find a permitted facility record and perform one approved, reversible update in the test tenant. | Do not attempt delete operations or expand the role's scope. |
| FacilityViewer | Find a facility/ward/room/bed detail and explain what can be viewed. | Confirm the experience remains read-only; do not use another account to bypass a denied action. |
| PatientRegistrar | Find a pre-seeded synthetic patient, review a duplicate-match warning where present, then book/check in to a reserved synthetic appointment and locate the queue status. | Use reserved future-dated test slots and synthetic identifiers only. Never use a real person's details. |
| ClinicalUser | Open an assigned synthetic queue item, confirm the synthetic patient identity, and find the permitted chart/history or draft workspace. | Use a preconfigured synthetic identity. Do not sign, amend or enter clinical content unless the environment has a separately approved synthetic clinician/privilege test fixture and the study task explicitly requires it. |
| Billing worklist | Open the identity-minimized pending-invoice worklist, locate a row by its synthetic queue token and explain its visible status and next permitted action. | Requires the participant's already-effective, same-assignment billing permission. Do not reveal identity, open a patient ledger, create an invoice, record payment or refund. |
| Admission / IPD | Only run a read-only request-review comprehension task if the exact admission role, scope and policy are approved and a corresponding synthetic persona already exists. | Otherwise record **Not run — approval/persona unavailable**. Do not add permissions, approve/reject requests or place beds as part of this study. |

The role list above is a coverage guide, not a claim that all roles or tasks are currently available. The moderator must check the effective test persona before inviting a participant to perform a task.

## 4. Pre-session checklist

Before the participant joins, the moderator and observer must record:

- Date/time, session code (non-identifying), moderator and observer.
- HeapCare Web, API and Local commit SHAs or deployed build identifiers.
- Environment name and confirmation that it is isolated Development/Test.
- Browser and version, operating system, viewport and zoom level.
- Test tenant, hospital and department labels; use synthetic names only.
- Role, effective assignment scope and the exact permissions already present for the test persona. Do not change them for the study.
- Synthetic patient/encounter/appointment/queue tokens needed for the selected scenario.
- Confirmation that email, SMS, payment and other external delivery integrations are disabled or routed to a non-delivering test sink.
- Confirmation that seeded records are disposable and the environment can be reset safely.
- Whether screen/audio recording is proposed, participant consent, storage location and retention owner. Prefer observer notes over recording where consent or approved storage is unavailable.

If any safety precondition is missing, do not improvise. Mark the affected task **Not run** and state the missing precondition.

## 5. Moderator opening script

Read this before the first task:

> Thank you for taking part. We are testing whether the software is understandable; we are not testing you. Some screens or tasks may be incomplete. Please say what you are looking for, what you expect to happen and what you think each status means as you work. I will avoid giving directions so we can learn where the interface is unclear. You may stop or skip any task at any time. The environment contains synthetic test data only. Please do not enter any real patient or personal information.

Explain the recording approach and obtain consent separately. Do not imply that participation is a job-performance assessment.

## 6. Task procedure

For each task:

1. Start from the normal landing page for the participant's assigned test account. Do not pre-open the target workspace.
2. Read the scenario prompt once. Do not mention menu names, button labels or the intended route.
3. Ask the participant to think aloud. Let them decide where to go and what to try.
4. Observe without taking control. When they stop, ask what they expected and what made them choose their last action.
5. If the participant is stuck, use the neutral prompts below. Do not reveal the next click.
6. Stop the task before any action that would cross the approved scope or safety boundary.
7. Ask the participant to explain what happened, whether they believe the task is complete and what they would do next.
8. Record the outcome and reset the synthetic test data before the next session.

### Neutral prompts

Use only when needed:

- “What are you looking for now?”
- “What did you expect to happen?”
- “What does this status mean to you?”
- “What would you do next?”
- “Is anything on this screen unclear?”
- “What makes you confident that you are in the correct hospital or department?”

Avoid leading prompts such as “Can you click Appointments?”, “The next step is Billing” or “You should see the patient here.”

### Example task prompts

Adapt the wording to the participant's actual job, approved role and available functionality. Do not add steps for features that are not implemented or approved.

**PatientRegistrar:** “A person with an appointment has arrived. Find the correct synthetic record, check the appointment details, complete the check-in that is available to your role, and tell me how you would know which team is responsible next.”

**ClinicalUser:** “You are ready to review the next item assigned to your department. Find the assigned synthetic work, confirm that you have the right test patient and tell me what information you are permitted to review before continuing.”

**FacilityViewer:** “A colleague asks which ward and room a particular synthetic facility record belongs to. Find the information you are allowed to see and explain whether you can change it.”

**Billing worklist:** “You have been asked to review the pending worklist. Find the synthetic visit identified by this queue token, explain its current status and tell me what the screen says should happen next.” The observer must use a test token, not a patient identifier.

**HospitalAdmin:** “You are setting up this test hospital for the first time. Starting from the landing page, show me where you would go to understand the current setup and identify the next available setup task.” Perform a mutation only when it is reversible, synthetic and within the account's existing permission.

For PlatformOperator and admission tasks, use the availability and safety conditions in the coverage table. Do not use these example prompts to imply that an unavailable workflow is ready.

## 7. What to measure

Record one result per task:

| Measure | Recording rule |
| --- | --- |
| Task outcome | Independent completion / completion after neutral prompt / not completed / safely stopped / not run |
| Time on task | Start when the prompt ends; stop when the participant says they are finished or the task is stopped |
| Assistance | Count moderator prompts and distinguish neutral prompts from any accidental direction |
| Navigation friction | Record wrong turns, backtracking, repeated menu visits and dead ends |
| Context understanding | Ask the participant to identify the active tenant/hospital/department and patient/encounter context when relevant |
| Status understanding | Ask the participant to explain the visible status and next step in their own words |
| Confidence | Ask for a 1–5 confidence rating after the task; this is self-reported, not a quality score |
| Safety | Record attempts to bypass denial, choose an unauthorized action or enter unnecessary identity/clinical data; stop before an unsafe action completes |

Do not combine time and success into a single score. A quick but unsafe or misunderstood completion is not a successful task.

## 8. Finding severity and follow-up

Classify each finding using the impact on the task and the existing safety boundaries:

- **Critical:** privacy, tenant isolation, authorization, identity confirmation, clinical safety or audit behavior could be bypassed or misrepresented. Stop the session and escalate; do not ask the participant to continue.
- **High:** a core task cannot be completed, the participant is routed to the wrong context, or the interface gives a materially misleading completion/error state.
- **Medium:** a repeated detour, unclear terminology, hidden next step or avoidable assistance materially slows the task.
- **Low:** visual or wording friction that does not prevent understanding or safe completion.

A finding must contain reproducible steps, role and approved test scope, expected vs observed behavior, relevant build SHA, sanitized evidence, impact and suggested owner. Separate an observed usability problem from a proposed solution. Do not convert one participant's preference into a new permission, workflow or clinical policy.

Route technical defects to focused issues/PRs with regression tests. Route policy questions to the existing product, hospital, privacy or clinical decision owner. Do not implement a policy change from a usability observation alone.

## 9. Session notes template

Copy this template for each scenario:

```text
Session code:
Date/time:
Role and job function (non-identifying):
Prior HeapCare familiarity:
Moderator / observer:
Web SHA:
API SHA:
Local/environment build:
Browser/version:
OS / viewport / zoom:
Test tenant / hospital / department:
Existing role assignment and scope verified:
Scenario:
Task outcome:
Time on task:
Neutral prompts used:
Wrong turns / backtracks:
Participant's explanation of current context:
Participant's explanation of status and next step:
Confidence (1–5):
Observed issue(s):
Severity:
Sanitized evidence reference:
Safety stop or unavailable precondition:
Follow-up owner / issue:
```

Use synthetic labels and session codes in the notes. Do not place recordings or screenshots containing real personal information in the repository.

## 10. Study report and exit criteria

After the sessions, publish a concise report that includes:

- Roles/tasks attempted, completed, not completed, safely stopped and not run.
- Participant count per role, described without identifying participants.
- Median and range of task time only where there are enough comparable observations; otherwise report individual anonymized observations.
- Repeated confusion points, dead ends, lost-context events and participant explanations of status/next step.
- Critical/high findings, owners, issue links and retest status.
- Exact Web/API/Local SHAs and test environment information.
- Tasks not run because approval, persona or safe test infrastructure was unavailable.
- Limitations, including roles not represented, short sample size and any recording restrictions.

The moderated usability work for #274 is not complete until representative first-time users have attempted the available role tasks, findings have been documented and material fixes have been retested. This report does not close #201 or establish WCAG 2.2 AA conformance. Manual native keyboard/screen-reader, contrast, zoom/reflow and qualified accessibility review must be completed separately.

## 11. Existing decisions this protocol preserves

- [HeapCare.Doc #274 — role-based first-time-user UX](https://github.com/HeapCare/HeapCare.Doc/issues/274): first-time role journeys and moderated task-success evidence.
- [HeapCare.Doc #201 — manual accessibility acceptance](https://github.com/HeapCare/HeapCare.Doc/issues/201): operating-system, browser, keyboard and assistive-technology matrix.
- [HeapCare.Doc #254 — billing identity and ledger decision](https://github.com/HeapCare/HeapCare.Doc/issues/254): patient identity and patient-wise ledger access remain gated.
- [HeapCare.Doc #198 — facility-site hierarchy and access boundaries](https://github.com/HeapCare/HeapCare.Doc/issues/198): no implied cross-hospital patient visibility or scope inheritance.
- [HeapCare.Doc #200 — IPD admission and bed-management foundation](https://github.com/HeapCare/HeapCare.Doc/issues/200): admission, requester/reviewer, bed and discharge policy remains separately governed.
- [HeapCare.Doc #245 — doctor identity, privileges and e-prescribing](https://github.com/HeapCare/HeapCare.Doc/issues/245): a ClinicalUser designation alone does not authorize privileged clinical actions.
