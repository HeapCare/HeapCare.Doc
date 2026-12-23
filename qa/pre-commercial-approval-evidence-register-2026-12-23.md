# HeapCare Pre-Commercial External Approval and Evidence Register

**Baseline date:** 2026-12-23  
**Owner:** HeapCare Product Owner  
**Operating status:** Standalone software; no registered legal entity, no GSTIN, and no hospital partner currently.

This register distinguishes Product Owner decisions from evidence that must come from a hospital, regulator/licensor, professional reviewer, independent assessor, or future legal entity. Product Owner approval must never be used to fabricate those external approvals.

## Status definitions

- **Product Decision Approved:** Product-level engineering default approved by the Product Owner.
- **Preparation In Progress:** Templates, workflow, evidence, or implementation are being prepared.
- **Evidence Pending:** Required external evidence has not been supplied.
- **External Approval Required:** A designated external authority must review and approve.
- **Technically Verified:** The related technical control/test has actually passed.
- **Not Applicable Yet:** The condition does not currently exist.
- **Activation Blocked:** A capability must remain disabled.

## Register

| ID | Area | Product Owner decision | Evidence / approval still required | Current status | Safe engineering action |
|---|---|---|---|---|---|
| GOV-01 | ADR-022 terminology | WHO ICD-10 and India/NRCeS SNOMED CT remain intended standards | NRCeS Affiliate Licence, relevant SNOMED deployment sublicense, WHO content permission/attribution review, future hospital medical-board approval | Product Decision Approved; Evidence Pending | Keep terminology metadata/versioning; gate licensed terminology content and distribution |
| GOV-02 | IPD SOP (#200) | Separate admission, bed reservation/assignment, transfer, cancellation, discharge; no automatic cross-hospital transfer; blocked-bed overrides require reason and audit | Actual hospital IPD SOP and authorized role-delegation matrix | Product Decision Approved; External Approval Required | Keep permissions separate and scoped; default deny where hospital policy is not configured |
| GOV-03 | Clinical credentials/privileges (#245) | Credential lifecycle and separation of requester, verifier, and approver are mandatory | Actual professional registration/qualification evidence and verification by future hospital authority; CMO/Medical Superintendent privilege approval | Product Decision Approved; External Approval Required | Build evidence capture and effective-dated privilege workflows; never auto-verify |
| GOV-04 | DPDP privacy (M28/M32) | Privacy-by-design, purpose-specific consent, rights workflow, legal hold, and data minimization | Actual Data Fiduciary identity, legal review, DPO/privacy owner where required, approved notice and grievance channels | Product Decision Approved; External Approval Required | Keep notices configurable/draft; use synthetic data; track commencement schedule |
| GOV-05 | Retention/legal hold | Configurable per-record-class retention; legal hold overrides deletion | Actual retention schedule and legal-hold policy approved by future hospital/legal counsel/Data Fiduciary | Product Decision Approved; External Approval Required | Implement policy engine and dry-run; no destructive production deletion |
| GOV-06 | OTP/SMTP security (M24) | OTP security hold remains enabled | Confirmation whether prior SMTP credentials exist; evidence of revocation/rotation if applicable; security review and delivery approval | Security Hold Active; Evidence Pending | Keep delivery blocked; do not store or expose secrets |
| GOV-07 | Independent penetration test (M31) | Internal security testing may proceed; independent clearance remains separate | Signed report from independent security assessor and accepted remediation evidence | Preparation In Progress; External Approval Required | Build threat model, scan/test evidence, remediation register |
| GOV-08 | Production KMS/key custody (M31/M37) | Provider-neutral KMS abstraction, key separation, audited access, controlled recovery | Future legal-entity cloud tenancy, named key custodians, approved key policy and recovery evidence | Preparation In Progress; External Approval Required | Design integration; use local-only keys for synthetic development data |
| GOV-09 | GST/financial approval (M17/M19) | Configurable tax rules; demo invoices must say DEMO — NOT A TAX INVOICE | Future legal entity/GSTIN if applicable, and CA/tax-advisor-approved classification and rates for actual hospital transactions | Not Applicable Yet; External Approval Required Before Statutory Invoicing | Do not issue statutory invoices; no invented GSTIN or hardcoded universal rate |
| GOV-10 | Offsite DR (M37) | Product RPO/RTO targets retained as design objectives: 15 minutes / 60 minutes | Production-like offsite environment, KMS/key recovery, live restore evidence and measured RPO/RTO | Preparation In Progress; External Infrastructure Pending | Run synthetic local restore and document limitations |
| GOV-11 | M40 usability/accessibility | Internal product-owner review and automated tests may proceed | Representative hospital-user evaluation and qualified accessibility evaluation | Preparation In Progress; External Evaluation Required | Maintain checklist; fix known accessibility defects; do not claim manual acceptance |
| GOV-12 | Restricted modules | M22/M23/M38/M39 remain disabled by default | Valid future organization/hospital approval through existing governed activation process | Activation Blocked | Preserve server-side default-deny and 409 behavior |

## Immediate non-blocking work

These activities can proceed now without a hospital or company registration:

1. Link this register to the release-readiness report and execution journal.
2. Keep policy notices, retention schedules, tax profiles, credential authorities, and operational SOPs configurable.
3. Implement approval-evidence metadata and immutable audit history.
4. Add fail-closed tests for missing, expired, rejected, or out-of-scope approvals.
5. Keep SNOMED CT content loading/distribution behind the appropriate licence/configuration gate.
6. Ensure demo and CI environments use synthetic data.
7. Keep OTP delivery blocked while the security hold is active.
8. Implement local encrypted backup/restore verification using synthetic data and clearly mark offsite production DR as pending.
9. Prepare independent security assessment and hospital usability packages.
10. Reconcile release readiness and feature register to this pre-commercial operating status.

## Do not treat these as completed

The following must not be marked Approved solely because the Product Owner approved the product defaults:

- SNOMED CT Affiliate Licence or deployment sublicense.
- WHO content permission where required.
- Hospital Medical Board or IPD SOP approval.
- Clinician credential verification for a real individual.
- DPO/legal counsel review.
- SMTP credential revocation confirmation.
- Independent penetration-test clearance.
- Production KMS custody.
- CA approval of a real hospital GST treatment.
- Live offsite production DR drill.
- Hospital usability/accessibility sign-off.

## Reassessment triggers

Reassess this register when HeapCare obtains a legal entity, GSTIN where applicable, hospital partner, clinical governance owner, privacy/legal owner, terminology licence, cloud/KMS tenancy, independent assessment, or hospital evaluation participants.

The absence of these items must not prevent completion of engineering preparation that can safely be performed in a standalone software environment.
