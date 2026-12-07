# Role-Based Usability and Manual Accessibility Runbook

**Status:** Execution protocol prepared; human sessions and native assistive-technology acceptance have not been performed by this document.  
**Last updated:** 5 December 2026  
**Related work:** [UX epic #274](https://github.com/HeapCare/HeapCare.Doc/issues/274), [manual accessibility acceptance #201](https://github.com/HeapCare/HeapCare.Doc/issues/201), [patient journey #264](https://github.com/HeapCare/HeapCare.Doc/issues/264), [doctor workspace #245](https://github.com/HeapCare/HeapCare.Doc/issues/245), [IPD foundation #200](https://github.com/HeapCare/HeapCare.Doc/issues/200).

## 1. Purpose

This runbook turns the remaining human acceptance gates into repeatable sessions with explicit setup, task cards, observation measures, accessibility combinations and evidence requirements.

It serves two distinct purposes:

1. **Moderated usability:** determine whether representative first-time hospital users can complete their real tasks without being taught HeapCare's internal module names or navigation.
2. **Manual accessibility:** verify complete role workflows with native operating systems, browsers, keyboards and screen readers. Automated Playwright, axe/semantic checks, browser-engine smoke tests and forced-colors emulation remain regression evidence; none of them substitutes for native testing or qualified review.

This is a test protocol, not a results report. All result fields must remain **Not run** until an identified tester completes the relevant task and records evidence. Do not mark an acceptance criterion as passed from a build, source inspection or automated test alone.

## 2. Safety, privacy and authorization boundaries

- Use a non-production environment and synthetic patients, staff, appointments, encounters, requests, beds and financial records only.
- Never enter, display, screenshot, record or commit real patient names, identifiers/MRNs, contact details, clinical notes, prescriptions, payment details, access tokens or secrets.
- Record candidate commit SHAs and sanitized evidence references. Store any screen recordings and native screenshots only in the approved restricted QA location; do not commit sensitive evidence to this repository.
- Keep server-side authorization, resource scope, identity confirmation and clinical-privilege enforcement unchanged. UI visibility is not an authorization boundary.
- Do not grant roles or permissions to make a test pass. A denied action is a valid expected result when the test identity lacks that capability.
- Do not use a clinical test identity to sign, prescribe, diagnose, order, dispense, administer medication, discharge or change a real care record. Use synthetic pre-production fixtures and only those operations already approved for that test identity.
- Do not treat an unoccupied bed as clean, reserved, ready or clinically available. The current bed board is a read-only occupancy view.
- Do not treat admission approval as bed placement. The admission request, inpatient episode and bed placement are distinct states and actions.
- Do not invent or assume an Admission Coordinator, Cashier, Nurse, Pharmacist or Diagnostician system role. Test an additional persona only when the pilot environment has an explicitly approved role/assignment and documented positive/negative scope matrix.
- TenantAdmin activation and clinical privilege grants remain gated by their respective approval records. Do not test hypothetical access as if it were enabled.

## 3. Test readiness checklist

Complete this checklist before scheduling participants.

| Readiness item | Required evidence | Status |
| --- | --- | --- |
| Candidate build | Web, API and Local commit SHAs and deployment/environment identifiers | Not run |
| Environment | Non-production URL, build date, timezone, browser policy and test-data reset procedure | Not run |
| Synthetic data | At least one synthetic tenant, two hospitals or departments for scope-denial checks, and synthetic patient/staff records | Not run |
| Identity setup | Test identities mapped to the intended role and explicit tenant/hospital/department assignments | Not run |
| Capability inventory | Export or review of effective permissions for each test identity; do not infer from role name | Not run |
| Workflow prerequisites | Synthetic appointment availability, queue entries, staff/provider linkage and facility hierarchy where needed | Not run |
| Clinical prerequisites | Approved, test-only clinician identity/credential/privilege and approved catalogue only when a signing/prescribing task is in scope | Not run |
| IPD prerequisites | Approved test-only requester/reviewer permissions and an approved policy worksheet before decision/placement mutations | Not run |
| Accessibility equipment | Native OS/browser/screen-reader versions and input devices recorded | Not run |
| Evidence handling | Restricted evidence folder, naming convention, retention owner and sanitization check | Not run |
| Facilitator and observer | Named moderator, note-taker and accessibility reviewer; avoid one person coaching and scoring their own task | Not run |

### Candidate and evidence identifiers

For every run, record:

- Run ID and test date/time (include timezone).
- Web SHA, API SHA and Local SHA. Record the deployment/environment version if it does not map one-to-one to a commit.
- Browser name and exact version; operating system and build.
- Assistive technology and version, or “keyboard-only”.
- Test identity alias (never email, password, token or real name), effective role, tenant, hospital and department scope.
- Viewport size, display scaling, zoom level, input device and relevant browser settings.
- Facilitator and observer aliases.
- Sanitized screenshot/video/report references in the approved restricted QA location.

## 4. Participant and moderator protocol

### Participant selection

Recruit representative hospital users who perform the task in their normal work. Prior HeapCare familiarity should be recorded, not silently treated as first-time experience. Do not substitute engineers or product owners for front-desk, clinical, admission, billing or administration users when assessing task intuitiveness.

Record participant role and experience band without collecting unnecessary personal data. Obtain consent before recording. A participant may stop at any time.

### Recommended session structure

A session can cover one role's core workflow and should normally fit in 45–60 minutes, including the debrief. Schedule additional sessions when the workflow or assistive-technology combination cannot be exercised without rushing.

1. Explain that the product is being tested, not the participant; ask the participant to think aloud.
2. Give the task card's goal and starting state only. Do not point to a module name, button or navigation path.
3. Let the participant attempt the task. Do not coach. If they ask for help, record the request and first provide only the neutral prompt: “What would you expect to do next?”
4. Stop immediately if the participant is about to use real data, bypass a permission boundary, create a duplicate patient, sign an unapproved clinical document or perform an out-of-scope financial/clinical action.
5. Record the outcome and observations before discussing the interface.
6. Ask what the participant expected, what was confusing, what they would do next and what they would change.
7. Reset synthetic data before the next participant.

### Moderator rules

- Do not teach internal terms such as route names, permission names, API concepts or implementation details.
- Do not say “click Reception”, “open IPD” or similar navigation hints unless that instruction is itself the approved task.
- Distinguish a user's misunderstanding from an application defect, missing capability, test-data problem or authorization denial.
- An inaccessible or intentionally unavailable action is not a usability pass merely because a tester cannot reach it. Record whether the product explains the boundary and the next safe step.
- Do not disclose patient identity in a role that should not see it.
- Capture the first point of confusion, not only the final outcome.

## 5. Current role coverage and task cards

The following six authenticated role baselines are the manual keyboard acceptance scope in issue #201. Each task card is deliberately limited to documented capabilities. Where an action depends on a permission, approved policy or clinical privilege, verify the effective assignment first. If the prerequisite is absent, record **Blocked by policy/setup** or **Not run**; do not add a grant to complete the script.

### R1 — PlatformOperator

**Goal:** complete a supported platform-level tenant lifecycle or administrator-provisioning task without entering tenant patient or clinical workspaces.

**Starting state:** signed in to a synthetic platform test tenant context with the PlatformOperator test identity; no tenant patient workspace opened.

**Task card:**
1. Find the current tenant lifecycle state.
2. Identify the supported next platform administration action.
3. Complete only the platform operation currently enabled for this identity.
4. Explain what changed and what still requires tenant-side administration.

**Observe:** Can the participant distinguish platform operations from hospital operations? Is tenant context unmistakable? Do any links expose patient/clinical data or imply platform staff have tenant clinical authority?

**Negative checks:** no tenant impersonation, patient chart access, clinical access or implicit TenantAdmin authority. If first TenantAdmin invitation/activation is unavailable because the governance worksheet/API gate is not approved, the correct result is an explicit blocked/not-available state, not a test workaround.

### R2 — HospitalAdmin

**Goal:** locate and complete an approved hospital setup or operational administration task.

**Starting state:** a synthetic hospital with a known department and facility hierarchy; the identity has only its current effective HospitalAdmin assignment.

**Task card:**
1. Identify the active hospital and department.
2. Find the staff/provider or facility setup item described by the moderator.
3. Complete one permitted setup change, or explain why the action is unavailable.
4. Return to the hospital's daily work area without losing the active context.

**Observe:** Is setup separated from daily patient work? Are scope and consequences clear before saving? Does the page show a reliable success or validation result?

**Negative checks:** no clinical signing, prescription, diagnosis, IPD or other clinical authority by implication; no cross-hospital administration outside the effective assignment.

### R3 — FacilityManager

**Goal:** update an allowed facility record within the assigned scope.

**Starting state:** synthetic department/facility hierarchy with one editable item and one item outside the user's scope.

**Task card:**
1. Find the facility item in the assigned scope.
2. Make one permitted create/update operation using the supplied synthetic values.
3. Verify the change.
4. Attempt to locate the delete operation only to confirm that destructive delete is not offered to this role; do not bypass the UI or call the API manually.

**Observe:** Can the participant identify department → ward → room → bed hierarchy? Are validation errors and saved state clear?

**Negative checks:** no delete operation, no out-of-scope mutation, no access to patient/clinical records through facility navigation.

### R4 — FacilityViewer

**Goal:** find and understand the current facility hierarchy without changing it.

**Starting state:** same synthetic facility fixture as R3, using the read-only identity.

**Task card:**
1. Find the assigned department and locate a ward, room and bed.
2. Explain which information is visible and what the occupancy state means.
3. Identify how to request a correction from an authorized administrator.

**Observe:** Is read-only status understandable? Are hidden/disabled actions explained? Does the occupancy language avoid implying cleanliness, reservation or readiness?

**Negative checks:** no create/update/delete controls and no mutation through direct navigation.

### R5 — PatientRegistrar

**Goal:** move a synthetic patient from discovery to a booked visit or walk-in and a visible queue state.

**Starting state:** synthetic patient fixture, active hospital/department/date and test appointments/availability as appropriate.

**Task card:**
1. Search for the supplied synthetic patient and confirm the correct hospital registration.
2. For a second synthetic case, follow the no-match path; review duplicate guidance before creating any record. Do not create a duplicate if the system presents a possible match.
3. Book an appointment when eligible availability is published; otherwise explain the no-availability state and choose the supported walk-in path if authorized.
4. Complete check-in/queue action when the test identity has the effective permission.
5. State the current visit/queue status and identify the next responsible team.

**Observe:** Does the user understand when appointment booking is optional? Are duplicate review, unavailable slots, loading, empty results, errors and success distinct? Is the queue token/status clear? Can the user recover without losing the patient context?

**Negative checks:** no cross-hospital patient lookup, no unauthorized chart or clinical note access, no identity bypass and no accidental duplicate registration. Cashier/billing tasks may be added only when the same test identity has an explicitly effective billing capability and the test fixture follows the approved finance policy.

### R6 — ClinicalUser

**Goal:** find assigned clinical work and complete only the OPD actions for which the synthetic identity has current server-verified authority.

**Starting state:** synthetic staff/provider link, assigned appointment or queue entry, exact hospital/department/date and an explicitly verified test credential/privilege when signing is to be tested.

**Task card:**
1. Find the assigned appointment or queue work without using patient identifiers in an unauthorized list.
2. Open the patient only through an authorized appointment/queue/encounter context.
3. Complete the explicit patient-identity confirmation step.
4. Review only the chart sections available to the identity.
5. Draft an encounter note. Sign/close/amend only when the identity's current capability and credential are verified and the test scenario is approved.
6. Explain the recorded encounter state and the next task.

**Observe:** Is patient identity confirmation unmistakable? Is the active encounter/hospital context clear? Are draft, signed, closed and amended states distinguishable? Are signed records visibly immutable?

**Negative checks:** no patient access outside the authorized relationship; no signing with an unlinked, unverified, expired, revoked or out-of-scope identity; no diagnosis catalogue or clinical permission assumptions while ADR-022 remains proposed; no prescription, diagnostic or IPD authority inferred from the ClinicalUser role alone.

### Additional journeys — only when separately approved

The following are not additional members of the six-role baseline matrix. They are conditional test tracks:

- **Admission request reviewer:** run positive approval/rejection only with an approved synthetic reviewer identity and an accepted six-role/scope/policy matrix. Verify source encounter, decision reason, actor attribution and exactly one episode on approval. For a read-only identity, verify that decision controls are absent and the page explains the access boundary.
- **Bed placement/transfer operator:** do not run a mutation until the hospital has approved bed readiness, reservation, transfer, override and role/scope rules. The current occupancy board is read-only and does not imply that a bed is ready.
- **Billing/cashier:** run only the existing billing operations that are both implemented and allowed for the exact test assignment. Do not invent invoice/deposit/credit/refund/discharge settlement policy. If and only if `billing.report.read` is already effective for the test identity, add a read-only daily collection report task: load the seeded date, explain the displayed business date/total/payment count/method breakdown, change to another seeded date and verify the prior figures clear before loading the new report. Test that a failed request is announced as an error with retry, never as zero collections. Do not grant `billing.report.read` merely to run this optional task; no finance reconciliation or statutory-report approval is implied.
- **Nurse, pharmacist, diagnostics and clinical discharge:** record as out of current acceptance scope until the respective APIs, role matrices, clinical policies and test identities are approved. Do not create placeholder success journeys.

## 6. Moderated usability scorecard

Score each task separately. A participant's success on one task must not mask failure on another.

| Outcome | Definition |
| --- | --- |
| Success — unassisted | Participant completes the intended task without facilitator help or a safety correction. |
| Success — neutral prompt | Participant completes after the single neutral prompt defined above; record the prompt. |
| Partial | Participant reaches the correct workspace or state but cannot complete the task, loses context, or needs a specific hint. |
| Failed | Participant cannot identify a safe next step, completes the wrong task, or abandons the task. |
| Blocked by policy/setup | The required capability, approved role, test fixture or governance decision does not exist. This is not a usability pass or product defect by itself. |
| Not run | Task was not attempted. State why. |

Record the following for every task:

| Measure | Record |
| --- | --- |
| Outcome | Success — unassisted / Success — neutral prompt / Partial / Failed / Blocked by policy/setup / Not run |
| Time on task | Start and stop timestamps; exclude moderator setup |
| Assistance | Number and exact wording of prompts |
| Wrong turns | Unintended navigation, repeated attempts, backtracking and dead ends |
| Context errors | Wrong hospital, department, date, patient, encounter or workflow state selected |
| State comprehension | Could the participant explain what happened and the next action? |
| Privacy / safety | Any attempted or actual disclosure or action outside the permitted scope |
| Participant confidence | Participant's own rating and explanation; do not substitute facilitator judgement |
| Findings | Reproducible observation, not a speculative cause |
| Evidence | Sanitized screenshot/video reference or “no recording” |

### Session summary template

Copy this block once per participant:

| Field | Value |
| --- | --- |
| Run / participant alias | Not recorded |
| Role and effective assignment | Not recorded |
| Prior experience | Not recorded |
| Candidate SHAs | Not recorded |
| Environment / browser / viewport | Not recorded |
| Tasks attempted | Not run |
| Unassisted successes | Not run |
| Neutral-prompt successes | Not run |
| Partial / failed tasks | Not run |
| Policy/setup blocks | Not run |
| Highest-severity safety/privacy observation | Not run |
| Top three confusion points | Not run |
| Participant's suggested change | Not recorded |
| Facilitator / observer | Not recorded |

Do not publish aggregate percentages until the number of attempted tasks and all blocked/not-run cases are visible in the report. A task blocked by missing policy is not included as a completed task.

## 7. Manual accessibility execution matrix

Run complete keyboard acceptance for all six role workflows on the primary combination. Use the other combinations for the applicable authenticated navigation, forms, tables, dialogs, live status, role-restricted controls and workflow segments. Record precisely which roles and tasks were exercised on each combination.

| ID | Operating system | Browser | Assistive technology / input | Required coverage | Status |
| --- | --- | --- | --- | --- | --- |
| A1 | Windows 11 | Chrome | NVDA | All six role workflows; full keyboard path | Not run |
| A2 | Windows 11 | Firefox | NVDA | Authenticated navigation, forms, tables, dialogs, live updates and role boundaries | Not run |
| A3 | Windows 11 | Edge | JAWS | Authenticated navigation and applicable role workflows, forms, dialogs and status announcements | Not run |
| A4 | macOS | Safari | VoiceOver | Authenticated navigation and applicable role workflows, forms, tables, dialogs and status announcements | Not run |
| A5 | macOS | Chrome | VoiceOver | Authenticated navigation and applicable role workflows, forms, tables, dialogs and status announcements | Not run |
| A6 | Ubuntu Linux | Firefox | Keyboard-only | Full keyboard navigation and applicable role workflows | Not run |
| A7 | Record actual OS | Brave | Keyboard and screen reader where available | Chromium-family smoke; record version and exact test scope | Not run |

The six combinations A1–A6 are the agreed primary coverage in issue #201. A7 is an additional Brave smoke test, not a replacement for Chrome, Edge or Safari.

### Keyboard and focus checks

For every role workflow exercised:

- Use the keyboard only. Verify a logical order through header, navigation, main content, forms, tables, actions and dialogs.
- Verify the skip link is reachable, visible when focused and moves focus to the main content.
- Confirm focus is visible and is not hidden behind sticky navigation, context selectors, side panels or modal overlays.
- Confirm there are no keyboard traps. Tab and Shift+Tab must leave components in a predictable order.
- Open and close dialogs. Verify focus moves into the dialog, remains contained while open, returns to the invoking control and Escape behaves safely.
- Verify menus, date/time selection, status filters, pagination, queue actions and confirmation controls are operable without a pointer.
- Verify disabled and read-only controls are distinguishable from active controls and do not receive misleading focus.
- At each save/submit/decision, verify the user can identify the result and next action.

### Screen-reader checks

Record the screen reader's announcement for:

- Page title, main landmark, navigation landmark and heading hierarchy.
- Form controls, accessible names, instructions, required state and validation errors.
- Table/list relationships, column/row context and status values.
- Loading, successful empty results, completed actions and failures.
- Dialog title, purpose, available actions and close behaviour.
- Role-restricted and read-only controls, including the explanation for a blocked action.
- Changed patient/hospital/department/date context and the resulting reset or re-query.
- Any dynamic content update that is important to task completion.

### Visual, contrast and reflow checks

- Measure normal text contrast against its actual background; record the measurement tool, foreground/background values and ratio. Verify WCAG 2.2 AA thresholds: 4.5:1 for normal text and 3:1 for large text. Do not rely on colour alone to communicate status.
- Measure relevant non-text controls, boundaries, icons and focus indicators against adjacent colours; record results against the applicable WCAG 2.2 AA non-text contrast criterion (3:1 where that criterion applies).
- Test native Windows High Contrast / forced-colors mode; emulation in a different browser or OS does not count as the native run.
- Test at 200% zoom and 400% reflow at the applicable viewport. Confirm content, controls and workflow operations remain available without two-dimensional page scrolling except where a genuinely two-dimensional data presentation is necessary.
- Test desktop, tablet and mobile widths; record viewport dimensions and any clipped, overlapping or unreachable controls.
- Verify sticky headers, modal overlays, banners and context selectors do not obscure focused controls or live announcements.
- Record reduced-motion behaviour and confirm important status information is not conveyed only through animation.

## 8. Accessibility defect record

Create one defect per reproducible finding. Do not group unrelated roles or browser combinations into a single issue if remediation ownership differs.

| Field | Required detail |
| --- | --- |
| Defect ID / link | Unique tracker ID |
| Severity | Blocker / Critical / Major / Minor / Observation, with rationale |
| WCAG reference | Success criterion and level, if confirmed by reviewer |
| Candidate SHA | Exact Web/API/Local SHAs |
| Reproduction context | OS/build, browser/version, AT/version, role/scope, viewport |
| Workflow/task | Exact task card and step |
| Steps | Minimal numbered reproduction |
| Expected | User-perceivable and operable result |
| Observed | Exact behaviour/announcement, without sensitive data |
| Impact | Task prevented, delayed, confused or made unsafe |
| Evidence | Sanitized restricted QA reference |
| Retest matrix | Exact combinations and tasks to repeat |
| Status | Open / In progress / Fixed awaiting retest / Retested / Accepted risk |

A suspected WCAG failure must be reviewed against the criterion before it is labelled a confirmed conformance defect. Record observations separately from confirmed criteria failures.

## 9. Evidence package and sign-off

For each completed session, produce a sanitized evidence package containing:

1. Run metadata and all candidate SHAs.
2. Participant role and anonymized experience context.
3. Task scorecards, with every task labelled using the outcome definitions above.
4. Navigation/context confusion notes and participant comments.
5. Manual accessibility matrix rows with exact OS, browser and assistive-technology versions.
6. Contrast measurements and 200%/400% reflow notes.
7. Defect links and affected role/browser combinations.
8. Sanitized screenshots and recordings stored only in the approved restricted QA location.
9. Retest results on exact updated SHAs.
10. Separate product owner, hospital representative and qualified accessibility reviewer conclusions.

### Required sign-off

| Reviewer | What they attest | Status |
| --- | --- | --- |
| Hospital role representative | Core task and workflow terminology reflect real operational work | Not obtained |
| Product owner | Findings, task outcomes and accepted limitations are documented | Not obtained |
| Security/privacy reviewer | Role/scope and synthetic-data safeguards were preserved | Not obtained |
| Qualified accessibility reviewer | Native manual evidence was reviewed and WCAG 2.2 AA conclusion is supported | Not obtained |
| Engineering owner | Fixes passed exact-head CI and required integrated retests | Not obtained |

Do not state “WCAG 2.2 AA conformant”, “manual accessibility passed”, “usability accepted” or “production ready” until the required evidence and qualified sign-offs exist. A completed automated pipeline is not a substitute.

## 10. Exit gates and current execution status

### Usability — issue #274

- [ ] First-time Reception participant completes patient discovery → safe duplicate review → appointment or walk-in → check-in/queue without facilitator instruction.
- [ ] First-time Doctor participant completes only the currently approved assigned-work and encounter tasks without bypassing identity/privilege gates.
- [ ] Admission participant understands request review, decision authority, episode creation and separate bed placement; any mutation is tested only after governance approval.
- [ ] Billing participant completes only the approved, implemented billing task for their effective assignment.
- [ ] Administration participants distinguish daily operations from facility/access configuration.
- [ ] Task success, task time, neutral prompts, wrong turns, context errors and confusion points are documented.
- [ ] Findings are converted to small, traceable fixes and retested on exact candidate SHAs.

### Accessibility — issue #201

- [ ] A1 all six role workflows.
- [ ] A2 Windows 11 + Firefox + NVDA.
- [ ] A3 Windows 11 + Edge + JAWS.
- [ ] A4 macOS + Safari + VoiceOver.
- [ ] A5 macOS + Chrome + VoiceOver.
- [ ] A6 Ubuntu + Firefox keyboard-only.
- [ ] A7 Brave smoke and version captured.
- [ ] Native Windows High Contrast, focus visibility and keyboard operation.
- [ ] Screen-reader labels, headings, landmarks, dialogs, status updates and data relationships.
- [ ] Contrast measurements and 200%/400% reflow.
- [ ] Tablet/mobile responsive workflow checks.
- [ ] Defects retested on exact SHAs.
- [ ] Qualified accessibility reviewer sign-off.

**Baseline on 5 December 2026:** this runbook is prepared; all human session, native assistive-technology, native High Contrast, measured contrast, reflow and reviewer sign-off fields remain **Not run / Not obtained** unless an independently dated evidence record is added. Do not close issues #201 or #274 on the basis of this protocol alone.

## 11. References

- [HeapCare UX acceptance epic #274](https://github.com/HeapCare/HeapCare.Doc/issues/274)
- [HeapCare manual accessibility acceptance #201](https://github.com/HeapCare/HeapCare.Doc/issues/201)
- [HeapCare patient journey #264](https://github.com/HeapCare/HeapCare.Doc/issues/264)
- [HeapCare doctor identity and e-prescribing #245](https://github.com/HeapCare/HeapCare.Doc/issues/245)
- [HeapCare IPD ADT/bed-management foundation #200](https://github.com/HeapCare/HeapCare.Doc/issues/200)
- [WCAG 2.2 Recommendation](https://www.w3.org/TR/WCAG22/)
