# HeapCare Enterprise UI Reference Wireframes

**Status:** Conceptual role-based samples, not final visual design or approved clinical workflow  
**Version:** 1.0 | **Date:** 2026-12-01  
**Parent:** [Enterprise Master Product Roadmap](../enterprise-master-roadmap.md)

The diagrams define intended information hierarchy and navigation. Names and figures are illustrative, not live patient data.

## 1. Shared application shell

~~~text
┌────────────────────────────────────────────────────────────────────────────────────────┐
│ HEAPCARE   [Hospital / Facility ▼]   [Patient / task search]     [Help] [Notifications]│
├──────────────────┬─────────────────────────────────────────────────────────────────────┤
│ WORKSPACE        │ Page title                              Date / shift / context       │
│                  ├─────────────────────────────────────────────────────────────────────┤
│ Overview         │                                                                     │
│ Patients         │ Main task area                                                     │
│ Appointments     │ - Status, queue or worklist                                        │
│ OPD              │ - Context-aware actions                                            │
│ IPD              │ - Patient and operational details                                 │
│ Diagnostics      │                                                                     │
│ Pharmacy         │                                                                     │
│ Billing          │                                                                     │
│ Reports          │                                                                     │
│ Administration   │                                                                     │
│                  │                                                                     │
├──────────────────┴─────────────────────────────────────────────────────────────────────┤
│ Tenant: Hospital Group   Facility: Main Hospital   Signed-in staff   Audit / support    │
└─────────────────────────────────────────────────────────────────────────────────────┘
~~~

Shell rules: only show authorized navigation; always show active tenant/facility; server-enforce patient search scope; provide breadcrumbs, loading/empty/error/success states and clear save feedback.

## 2. Reception / patient registration

~~~text
┌────────────────────────────────────────────────────────────────────────────────────────┐
│ RECEPTION DESK                                      [New registration] [Walk-in check-in]│
├────────────────────────────────────────────────────────────────────────────────────────┤
│ Find patient: [ UHID / MRN / Name / Mobile __________________________ ] [Search]        │
│ Filters: [Hospital ▼] [Department ▼] [Today's arrivals ▼]                              │
├────────────────────────────────────────────────────────────────────────────────────────┤
│ ARRIVALS / APPOINTMENTS                                  WAITING: 18   CHECKED IN: 7    │
│ ┌─────────┬───────────────┬────────────┬────────────┬─────────────┬─────────────┐       │
│ │ Token   │ Patient       │ Time       │ Department │ Status      │ Action      │       │
│ ├─────────┼───────────────┼────────────┼────────────┼─────────────┼─────────────┤       │
│ │ OPD-014 │ Patient A     │ 09:30      │ General    │ Arrived     │ Open        │       │
│ │ OPD-015 │ Patient B     │ Walk-in    │ Paediatrics│ Registered  │ Check-in    │       │
│ └─────────┴───────────────┴────────────┴────────────┴─────────────┴─────────────┘       │
│                                                                                         │
│ PATIENT QUICK VIEW                         TODAY'S WORK                                 │
│ Approved identifiers / contact             New registrations       [count]             │
│ Identity-match warning                     Pending check-in         [count]             │
│ [Open permitted chart] [Book appointment]   [View queue]                                 │
└────────────────────────────────────────────────────────────────────────────────────────┘
~~~

A possible duplicate opens a controlled match-review flow. Never silently create a duplicate or merge records. Reception sees only permitted identity fields, not unrestricted clinical details.

## 3. Doctor workspace and Patient Chart

~~~text
┌────────────────────────────────────────────────────────────────────────────────────────┐
│ DOCTOR WORKSPACE                   [My queue ▼] [Department ▼] [Shift / date]           │
├─────────────────────────────┬──────────────────────────────────────────────────────────┤
│ MY QUEUE (12)               │ PATIENT CHART — Patient A                                │
│ ┌──────┬──────────┬────────┐│ Identity: approved patient identifiers                    │
│ │Token │Patient   │Status  ││ Allergies / alerts: reviewed and timestamped              │
│ ├──────┼──────────┼────────┤├──────────────────────────────────────────────────────────┤
│ │014   │Patient A │Waiting ││ Tabs: Overview | History | Encounters | Reports           │
│ │015   │Patient B │In visit││ Prior diagnoses / medicines / relevant history           │
│ └──────┴──────────┴────────┘├──────────────────────────────────────────────────────────┤
│                             │ CURRENT OPD ENCOUNTER                                     │
│                             │ Vitals: [BP] [Pulse] [Temp] [SpO₂] [Weight]               │
│                             │ Symptoms / HPI: [....................................]   │
│                             │ Examination:     [....................................]   │
│                             │ Diagnosis:       [Search approved catalogue]              │
│                             │ Plan:            [....................................]   │
│                             │ [Save draft] [Add order] [Create prescription]            │
│                             │ [Sign and complete] — only with active verified privilege│
└─────────────────────────────┴──────────────────────────────────────────────────────────┘
~~~

Signed content is immutable except through an attributed amendment. Prescription authoring, signing, pharmacy dispensing and inpatient medication administration are separate lifecycles. Show verified doctor identity and active facility/department privilege context.

## 4. Admission desk / bed management

~~~text
┌────────────────────────────────────────────────────────────────────────────────────────┐
│ ADMISSION & BED MANAGEMENT      [Requests] [Bed board] [Transfers] [Discharge planning]│
├───────────────────────────────┬────────────────────────────────────────────────────────┤
│ ADMISSION REQUESTS (5)        │ BED STATUS                                              │
│ ┌──────────┬────────┬────────┐│ ┌──────────┬───────────┬──────────┬───────────┐         │
│ │Patient   │Ward    │Priority││ │Ward      │Available  │Occupied  │Blocked    │         │
│ ├──────────┼────────┼────────┤│ ├──────────┼───────────┼──────────┼───────────┤         │
│ │Patient A │General │Routine ││ │Ward A    │4          │16        │1          │         │
│ │Patient B │ICU     │Urgent  ││ │Ward B    │2          │18        │0          │         │
│ └──────────┴────────┴────────┘│ │ICU       │0          │8         │2          │         │
│                               │ └──────────┴───────────┴──────────┴───────────┘         │
│ SELECTED REQUEST                                                                        │
│ Patient + source OPD encounter + requesting doctor + reason + approval history          │
│ [Review] [Approve] [Reject with reason] [Waitlist]                                     │
│ Placement: [Ward ▼] [Room ▼] [Bed ▼] [Check constraints] [Confirm]                     │
└───────────────────────────────┴────────────────────────────────────────────────────────┘
~~~

A doctor recommendation is not an admission and does not reserve a bed. Approval, placement and occupancy are separate states with concurrency protection.

## 5. Nurse / inpatient care workspace

~~~text
┌────────────────────────────────────────────────────────────────────────────────────────┐
│ NURSING WORKSPACE                        [Ward ▼] [Shift ▼] [My assigned patients]     │
├───────────────────────────────┬────────────────────────────────────────────────────────┤
│ ASSIGNMENTS (8)               │ PATIENT B — Ward A / Bed 12                            │
│ ┌──────────┬───────┬─────────┐│ Alerts: allergy / fall-risk / isolation if applicable   │
│ │Patient   │Bed    │Due      │├────────────────────────────────────────────────────────┤
│ │Patient A │A-10   │Vitals   ││ Timeline: Admission | Observations | Orders | Notes     │
│ │Patient B │A-12   │Medicine ││                                                        │
│ │Patient C │A-14   │Review   ││ OBSERVATION ENTRY                                      │
│ └──────────┴───────┴─────────┘│ [BP] [Pulse] [Temp] [Resp] [SpO₂] [Pain score]          │
│                               │ [Save observation]                                    │
│                               │ TASKS / ORDERS                                        │
│                               │ Due medication administration (verified active order)│
│                               │ [Record administration] [Record exception]            │
│                               │ Intake/output | Care plan | Shift handover              │
│                               │ [Escalate abnormal observation]                        │
└───────────────────────────────┴────────────────────────────────────────────────────────┘
~~~

Viewing an order must never imply the medicine was administered. Administration or an exception is a distinct, attributable clinical event.

## 6. Pharmacy workspace

~~~text
┌────────────────────────────────────────────────────────────────────────────────────────┐
│ PHARMACY WORKSPACE                       [Outlet ▼] [Prescription queue] [Inventory]   │
├───────────────────────────────┬────────────────────────────────────────────────────────┤
│ QUEUE (9)                     │ SELECTED SIGNED PRESCRIPTION                            │
│ ┌────────┬──────────┬────────┐│ Patient + encounter + prescriber + signed timestamp     │
│ │Rx ID   │Patient   │Status  │├────────────────────────────────────────────────────────┤
│ │RX-108  │Patient A │New     ││ Medicine / dose / route / frequency / duration          │
│ │RX-109  │Patient B │Partial ││ Pharmacist validation and safety checks                │
│ └────────┴──────────┴────────┘│ Batch: [Batch ▼] [Expiry] [Available qty]               │
│                               │ [Dispense] [Partial dispense] [Intervention]            │
│ STOCK                         │ [Return / cancel with reason]                          │
│ Medicine / batch / expiry     │ Dispense history and stock-movement audit               │
│ Available / reorder level     │                                                        │
└───────────────────────────────┴────────────────────────────────────────────────────────┘
~~~

Pharmacists cannot silently rewrite the signed clinician instruction. Substitution or clarification follows approved policy and is audited.

## 7. Billing / patient ledger workspace

~~~text
┌────────────────────────────────────────────────────────────────────────────────────────┐
│ BILLING & PATIENT LEDGER                           [Find patient] [Pending settlements]│
├────────────────────────────────────────────────────────────────────────────────────────┤
│ PATIENT: Patient A   HOSPITAL: Main Hospital   CARE EPISODE: [OPD / IPD ▼]             │
├────────────────────────────────────────────────────────────────────────────────────────┤
│ LEDGER ITEMS                                                                            │
│ ┌──────────┬────────────────┬──────────┬───────────┬────────────┐                      │
│ │Date      │Charge source   │Reference │Amount     │State       │                      │
│ │01-Dec    │Consultation    │ENC-101   │...        │Posted      │                      │
│ │01-Dec    │Lab test        │ORD-203   │...        │Pending     │                      │
│ └──────────┴────────────────┴──────────┴───────────┴────────────┘                      │
│ Gross charges: ...   Payments: ...   Adjustments: ...   Outstanding: ...               │
│ [Estimate] [Invoice] [Take payment] [Receipt] [Refund / credit note — permission gated]│
│ Audit: source transaction, actor, approver, timestamp and reason                        │
└────────────────────────────────────────────────────────────────────────────────────────┘
~~~

Ledger entries reconcile to source transactions. Operational receipts and invoices must be distinctly identified from statutory tax invoices.

## 8. Laboratory / radiology worklist

~~~text
┌────────────────────────────────────────────────────────────────────────────────────────┐
│ DIAGNOSTICS                           [Laboratory ▼] [Worklist] [Critical results]      │
├────────────────────────────────────────────────────────────────────────────────────────┤
│ Filters: [Date] [Department] [Priority] [Status] [Order / patient search]              │
│ WORKLIST                                                                                │
│ ┌─────────┬──────────┬──────────────┬───────────┬────────────┬────────────────────────┐ │
│ │Order    │Patient   │Test / study  │Specimen   │Status      │Next action             │ │
│ │ORD-203  │Patient A │CBC           │Collected  │Processing  │Enter result            │ │
│ │ORD-204  │Patient B │Chest X-ray   │N/A        │Scheduled   │Acquire / report        │ │
│ └─────────┴──────────┴──────────────┴───────────┴────────────┴────────────────────────┘ │
│ Result: values + units → reference validation → approval → publish to permitted chart   │
│ Critical result: acknowledge / escalate → record recipient and timestamp                │
└────────────────────────────────────────────────────────────────────────────────────────┘
~~~

## 9. Hospital administrator workspace

~~~text
┌────────────────────────────────────────────────────────────────────────────────────────┐
│ HOSPITAL OVERVIEW                       [Facility ▼] [Today ▼] [Configure]              │
├────────────────────────────────────────────────────────────────────────────────────────┤
│ SETUP & READINESS                                                                       │
│ Departments ✓  MRN policy ✓  Staff assignments !  Billing catalogue !  Beds !          │
├────────────────────────────────────────────────────────────────────────────────────────┤
│ OPERATIONS                                                                              │
│ OPD arrivals     Queue waiting     IPD census     Bed occupancy     Collections         │
│ [count]           [minutes]          [count]        [%]               [amount]            │
├────────────────────────────────────────────────────────────────────────────────────────┤
│ [Manage staff & roles] [Departments / units] [Service catalogue] [Wards / beds]         │
│ [Audit & access reviews] [Reports] [Facility configuration]                             │
│ Alerts: failed integration | low stock | overdue critical result | backup / service     │
└────────────────────────────────────────────────────────────────────────────────────────┘
~~~

Administrators see operational aggregates appropriate to their scope. Clinical record access requires separate authorization and audit.

## 10. Patient journey: OPD to IPD and discharge

~~~mermaid
flowchart TD
  A[Patient search / registration] --> B[Appointment or walk-in]
  B --> C[Check-in and queue]
  C --> D[Doctor consultation]
  D --> E{Next clinical plan}
  E -->|Outpatient| F[Signed OPD prescription / diagnostic orders]
  F --> G[Pharmacy / diagnostics]
  G --> H[OPD billing and follow-up]
  E -->|Admission requested| I[Admission request linked to OPD encounter]
  I --> J[Authorized admission review]
  J -->|Reject or defer| K[Reason recorded; safe outpatient or referral plan]
  J -->|Approve| L[Create separate IPD admission episode]
  L --> M[Bed / ward assignment]
  M --> N[Doctor rounds and nursing care]
  N --> O[Medication reconciliation and MAR]
  N --> P[Lab / imaging / procedures]
  O --> Q[Clinical discharge decision]
  P --> Q
  Q --> R[Discharge summary and instructions]
  R --> S[Financial settlement tracked separately]
  S --> T[Bed release and follow-up]
~~~

**Non-negotiable invariants:** one patient identity; OPD encounter and IPD admission are separate linked records; recommendation is not admission or bed occupancy; OPD prescription is not silently converted to MAR; clinical discharge differs from financial settlement; state transitions are authorized, audited and concurrency-safe.

## 11. Role-to-workspace navigation

~~~mermaid
flowchart LR
  Shell[Shared HeapCare shell] --> Admin[Hospital admin]
  Shell --> Reception[Reception]
  Shell --> Doctor[Doctor / clinical]
  Shell --> Nurse[Nursing / IPD]
  Shell --> Admission[Admission / bed board]
  Shell --> Diagnostics[Lab / radiology]
  Shell --> Pharmacy[Pharmacy]
  Shell --> Billing[Billing / finance]
  Shell --> Patient[Patient / guardian portal]
  Doctor --> Chart[Patient Chart and encounter]
  Nurse --> MAR[Assigned patients and MAR]
  Admission --> ADT[Admission / transfer / discharge]
  Diagnostics --> Results[Orders / results]
  Pharmacy --> Dispense[Prescription / stock]
  Billing --> Ledger[Ledger / payments]
  Patient --> Records[Own / delegated records]
~~~

A person may hold multiple roles, but the server determines which operations and records are available in each active context.

## 12. Responsive and accessibility behaviour

- **Desktop:** persistent navigation, wide worklists and side-by-side patient context.
- **Tablet:** collapsible navigation, single-column patient workspace, large action targets and no horizontal overflow.
- **Mobile:** patient portal and selected staff tasks first; do not assume every clinical workstation is suitable for mobile.
- **Keyboard:** predictable tab order, visible focus, complete operations and no keyboard traps.
- **Screen readers:** meaningful labels/headings, status announcements and accessible validation.
- **Visual:** sufficient contrast, non-colour status cues, zoom/reflow and visible saved/unsaved state.
- **Localization:** English/Hindi/Marathi-ready labels, formats and templates; translations validated by native speakers and hospital users.

## 13. Review before implementation

Validate with reception, doctors, nursing, admission staff, pharmacists, laboratory/radiology, billing/accounting, hospital leadership and accessibility reviewers. These diagrams are starting points for requirements and usability validation, not final screen specifications or clinical approval.
