# HeapCare Pre-Commercial Governance Baseline

**Decision date:** 2026-12-23  
**Decision authority:** HeapCare Product Owner  
**Status:** Product-level defaults approved for engineering preparation. This is not a hospital, company, statutory, clinical, legal, licensing, tax, or independent assurance approval.

## 1. Confirmed operating context

The Product Owner has confirmed:

- HeapCare is currently a standalone software product.
- HeapCare does not yet have a registered legal entity.
- HeapCare does not currently have a GSTIN.
- HeapCare does not currently have a hospital partner or customer acting as a clinical operator.
- The Product Owner is the sole decision-maker for product scope and product-level engineering defaults.

HeapCare is not currently authorized by this document to operate a hospital, process real patient information as a hospital's system, issue statutory tax invoices, or claim external clinical, legal, regulatory, licensing, or independent security approval.

## 2. Authority boundary

The Product Owner may approve product architecture, engineering defaults, product-level security/privacy requirements, synthetic demo behavior, draft templates, and future-hospital configuration defaults.

The Product Owner cannot solely by being the product decision-maker act as a hospital Medical Superintendent/Medical Board, a professional credential verifier, a formally appointed Data Protection Officer or legal counsel, a Chartered Accountant/tax advisor, SNOMED/NRCeS or WHO licensing authority, independent penetration tester, future legal entity's KMS custodian, or hospital-user evaluator. These approvals require the relevant future organization or external party.

## 3. Product-level decisions

### 3.1 Clinical terminology — ADR-022

**Product decision:** Retain WHO ICD-10 and SNOMED CT India/NRCeS as the intended terminology standards for the product architecture.

Engineering requirements:

- Preserve terminology system, code, display term, release/version, status, and source provenance.
- Never treat codes from different terminology systems as interchangeable.
- Preserve signed-record immutability and append-only corrections.
- Pin terminology releases; do not silently change code meaning.
- Do not bundle, redistribute, expose search/reference-set content, or ship SNOMED CT derivatives unless the relevant Affiliate Licence and distribution/sub-licensing rights are held.
- For India deployments, track the NRCeS Affiliate Licence and applicable end-user sublicense for each deployment.
- Until licensing is evidenced, gate terminology-content import/deployment. Synthetic test fixtures must not be presented as a licensed production terminology distribution.
- Review WHO ICD-10 attribution and permissions before redistributing WHO content.

**External evidence pending:** NRCeS/SNOMED CT Affiliate Licence; applicable deployment sublicensing; any required WHO permission/attribution review; future hospital medical-board acceptance.

Official references:
- NRCeS FAQ: https://www.snomedctnrc.in/faqs
- NRCeS SNOMED CT: https://www.nrces.in/standards/snomed-ct

### 3.2 IPD operational baseline — Issue #200

**Product decision:** Adopt the following as configurable product defaults, not as a hospital-approved SOP:

- Admission may be recorded before a bed is allocated; admission and bed placement are separate audited events.
- Bed lifecycle remains explicit: Available, Reserved, Occupied, Cleaning, Blocked, and OutOfService.
- Bed assignment and transfer remain within the same hospital by default.
- A blocked-bed override requires a dedicated permission, mandatory reason, actor, timestamp, and audit event.
- Discharge closes the active placement and preserves admission/placement history.
- Cross-hospital transfers are not inferred from a shared tenant or facility hierarchy.
- Admission, bed assignment, bed transfer, cancellation, and discharge remain separate capabilities.
- Permission assignability does not itself grant permission to any user or role.
- No default role receives admission/discharge authority solely because it is HospitalAdmin, FacilityManager, or ClinicalUser.

Every future hospital must approve actual admission criteria, discharge authority, reservation policy, blocked-bed exceptions, cancellation rules, and role-to-permission matrix before live IPD workflows are enabled.

**External evidence pending:** Hospital IPD SOP and authorized hospital role-delegation approval.

### 3.3 Clinician identity and privileges — Issue #245

**Product decision:** Clinical privileges require evidence-backed verification and explicit approval by an authorized future hospital clinical-governance role.

Credential lifecycle states:

- NotSubmitted
- PendingReview
- Verified
- Rejected
- Expired
- Suspended
- Revoked

Capture credential type, issuing authority, registration identifier, specialty, validity dates, evidence reference, verification date, verifier identity/authority, decision reason, and audit history where applicable.

Controls:

- A clinician cannot approve their own credential or privilege.
- A system administrator may provision technical access but cannot make clinical credential decisions.
- Expired, suspended, rejected, and revoked credentials must not retain active clinical privileges.
- Privileges must be effective-dated and scoped to the appropriate hospital/department.
- A populated field or uploaded file does not make a credential Verified.

**External evidence pending:** Actual professional registration/qualification evidence, verification by an authorized hospital credentialing authority, and Medical Superintendent/CMO or equivalent privilege approval.

### 3.4 Privacy and DPDP preparation — M28/M32

**Product decision:** Apply privacy-by-design and data minimization now. Treat privacy notices and consent wording as configurable drafts until an actual Data Fiduciary, legal entity, processing purposes, contact channels, and privacy owner are identified.

Engineering requirements:

- Separate consent purposes; do not bundle optional communications consent with essential care operations.
- Record notice version, purpose, actor, patient/guardian relationship, timestamp, source, and withdrawal/correction history.
- Support withdrawal where consent is the applicable legal basis.
- Support data-subject request intake, tracking, assignment, response evidence, and audit.
- Legal hold suspends otherwise eligible deletion.
- Restrict access by tenant, hospital, department, and purpose.
- Keep real patient data out of development and demo environments.
- Use synthetic demo records only until a lawful operating arrangement and approved data-processing setup exist.
- Do not invent a DPO, Data Fiduciary, grievance contact, processor list, retention period, or legally approved notice.

Track the phased commencement schedule in the DPDP Act notifications and DPDP Rules, 2025. Do not claim every provision is already in force. Re-check official Gazette/MeitY notifications before production launch.

References:
- MeitY DPDP Rules, 2025: https://www.meity.gov.in/static/uploads/2025/11/53450e6e5dc0bfa85ebd78686cadad39.pdf
- Official Gazette: https://egazette.gov.in/WriteReadData/2025/267650.pdf

**External evidence pending:** Legal review of the actual operating model and notices, identification/appointment of accountable privacy roles where required, and approval by the future Data Fiduciary.

### 3.5 Records retention and legal hold

**Product decision:** Do not hardcode universal retention periods.

Configure schedules by record class, with applicable legal/contractual source, approved retention rule, trigger event, responsible policy owner, effective date/version, review date, disposal eligibility, and legal-hold override/release authority.

Provide dry-run reports and require explicit human authorization before disposal. Legal hold always overrides routine deletion. Do not silently delete or rewrite signed clinical records or audit history.

**External evidence pending:** Actual retention schedule approved by the future hospital/legal counsel/Data Fiduciary.

### 3.6 OTP and SMTP security — M24

**Product decision:** Keep the OTP service security hold enabled.

Preserve CSPRNG generation, keyed HMAC verification, fixed-time comparison, atomic one-time consumption, resend invalidation, attempt limits, rate limiting, tenant/subject/purpose binding, and PII/code redaction.

All real delivery remains blocked while the hold is active. Do not add live SMTP credentials to source control, demo configuration, or logs. Add a credential inventory and revocation evidence record without exposing secret values. Treat prior SMTP credential existence/revocation as unknown until verified.

**External evidence pending:** If prior credentials exist, evidence of revocation/rotation; documented security review; explicit approval by the authorized future infrastructure/security owner.

### 3.7 Independent security assessment — M31

**Product decision:** Internal security engineering and automated assurance may proceed. Internal tests, CI, CodeQL, dependency scans, and penetration-test preparation must not be described as an independent penetration test.

Prepare a threat model, data-flow and attack-surface inventory, authentication/authorization results, cross-tenant tests, API/Web security test scope, dependency/container scans, secret-handling and redaction assessment, vulnerability register, and external assessor rules of engagement.

**External evidence pending:** Independent assessor's signed report and accepted remediation evidence.

### 3.8 KMS and production key custody — M31/M37

**Product decision:** Use a provider-neutral key-management abstraction until a legal entity and cloud tenancy are selected.

Requirements:

- Use managed KMS/HSM capabilities in future production where available.
- Use envelope encryption and separate data-encryption keys from key-encryption keys.
- Never store production master keys with database backups or application source.
- Separate key administration from key use.
- Record key version, rotation, access, recovery, and revocation events.
- Document two-person approval for sensitive key recovery/administration.
- Never commit secrets, certificates, private keys, or credentials.
- Use local-only development keys only for synthetic data.

**External evidence pending:** Future legal-entity cloud tenancy, named key custodians, approved key policy, and verified recovery procedure.

### 3.9 GST and financial configuration — M17/M19

**Confirmed status:** HeapCare currently has no registered legal entity and no GSTIN.

**Product decision:**

- Do not generate or represent output as a statutory GST tax invoice for HeapCare.
- Demo invoices must be clearly marked **DEMO — NOT A TAX INVOICE**.
- Do not invent a GSTIN or use a real-looking placeholder.
- Build configurable tax profiles for future hospital deployments.
- Support supplier/recipient identity, invoice type, financial year, numbering, place of supply, HSN/SAC, taxability, CGST/SGST/IGST components, rounding, credit/debit notes, and audit history as applicable.
- Do not hardcode a universal tax rate or assume healthcare services, pharmacy sales, diagnostics, and commercial supplies have identical treatment.
- Keep tax profiles inactive until the future legal entity/hospital provides verified registration and approved classifications.

**External evidence pending:** Future legal-entity/GST registration details where applicable and CA/tax-advisor approval of actual hospital tax treatment and invoice configuration.

### 3.10 Backup and disaster recovery — M37

**Product decision:** Retain the documented product engineering targets as proposed design objectives:

- RPO: 15 minutes or less.
- RTO: 60 minutes or less.

These are design objectives, not achieved production measurements or guarantees.

Engineering tasks: verify encrypted backup generation/integrity, key separation/recoverability, isolated restore using synthetic data, schema/application compatibility, tenant isolation after restore, measured timings, and documented deviations. Create offsite-backup and KMS runbooks.

A local rehearsal can be completed before hosting exists. A live offsite DR drill remains pending until a production-like offsite environment, backup destination, and independent recovery key are available.

### 3.11 Accessibility and usability — M40

**Product decision:** Internal product-owner walkthroughs and automated accessibility tests may proceed with synthetic data.

- Preserve en-IN, hi-IN, and mr-IN localization.
- Test keyboard-only and screen-reader journeys.
- Test responsive desktop, tablet, and mobile layouts.
- Test receptionist, doctor, nursing, pharmacy, billing, and administrator journeys.
- Track issues by severity and retain evidence.
- Do not claim hospital-user acceptance from an internal developer/product-owner walkthrough.
- Do not claim manual WCAG conformance without appropriate evaluation.

**External evidence pending:** Moderated evaluation by representative hospital users and qualified accessibility reviewer when participants are available.

## 4. Restricted capability activation

Keep these modules server-side disabled unless the existing approved activation workflow receives valid evidence and authorization:

- M22 HR and Payroll.
- M23 Patient Portal and Mobile.
- M38 AI-Assisted Operations.
- M39 Smart Hospital IoT.

Preserve default-deny behavior and the existing 409 Conflict contract. Product Owner approval of software defaults does not substitute for a future hospital's approval to activate these capabilities.

## 5. Demo and pre-commercial data policy

Until a legal entity and hospital operating arrangement exist:

- Use synthetic patient and clinician identities only.
- Do not import real hospital data or real patient records.
- Do not enable production SMS/email delivery.
- Do not process real payment transactions.
- Do not expose public demo admin credentials.
- Clearly label invoices, clinical encounters, and reports as demonstration data.
- Keep restricted capabilities disabled.
- Maintain separate development, demo, and future production configuration.
- Ensure demo reset and synthetic-data reseeding are repeatable.

## 6. Reassessment triggers

Revisit this baseline when HeapCare registers a legal entity, obtains a GSTIN where applicable, signs a hospital design partner/customer, appoints clinical/privacy/legal owners, obtains terminology licences, selects a cloud/KMS tenancy, completes an independent assessment, or arranges hospital evaluation participants.

## 7. Product Owner decision record

The Product Owner confirms the pre-commercial context and approves the product-level engineering defaults in this document. This approval is limited to HeapCare product design and does not represent hospital, legal, clinical, statutory, licensing, tax, or independent assurance approval.

| Field | Value |
|---|---|
| Decision role | HeapCare Product Owner |
| Decision date | 2026-12-23 |
| Product status | Standalone software product |
| Legal entity | Not registered |
| GSTIN | Not available |
| Hospital partner | None currently |
| Scope | Product-level engineering and governance defaults |
| External approvals | Pending where applicable |
