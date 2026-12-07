# Billing Patient Identity and Ledger Visibility Decision

- **Status:** Product-owner direction approved 2026-12-07 for minimum-necessary display and authorization design. Runtime identity exposure and ledger search remain behind implementation/test gates.
- **Decision authority:** HeapCare product owner. No external hospital finance, privacy or legal approver is currently appointed; this is not a legal/privacy sign-off or permission grant.
- **Related:** HeapCare.Doc #254, ADR-008, ADR-019 and the TenantAdmin decision worksheet.

## 1. Approved product direction

The Billing workspace may display only:
- Patient Name.
- The Hospital-local MRN for the selected Hospital/CareFacility.

Date of birth is hidden in Billing. Do not display patient phone, address, guardian details, clinical notes, diagnoses, prescriptions, medication history or other chart fields in the billing context unless a separate product decision authorizes a narrowly defined use.

## 2. Authorization contract

Patient identity is not implied by a billing permission. An identity lookup or patient-name/MRN search must require all of the following on the same active role assignment:
- billing.invoice.read; and
- patient.identity.read; and
- scope covering the same selected Hospital (and Department where the billing resource is department-scoped).

Do not combine permissions from one assignment with scope from another. Do not add these grants to TenantAdmin or any baseline role as a side effect of this decision. If either permission is missing, Billing continues to show the existing minimum queue-token/invoice context without patient identity.

## 3. Search and result boundaries

- Invoice number, queue token and business-date range remain normal billing worklist filters.
- Patient Name and hospital-local MRN may be used as bounded search keys only after the composite authorization rule above is satisfied.
- Results are restricted to the selected Hospital/CareFacility and authorized Department scope. No Tenant-wide or cross-Hospital patient search is implied.
- Search must be paginated, bounded and non-enumerable across unauthorized scopes. Use non-disclosing not-found/forbidden behavior consistent with existing APIs.
- MRN is Hospital/CareFacility-local and must never be treated as a global patient identifier.

## 4. API and data safeguards

- Keep InvoiceDto and ReceiptDto identity-minimized; do not add patient name or MRN merely because the database has PatientId.
- Resolve minimum identity through a separate API contract using the existing patient-identity authorization path, or an explicitly reviewed equivalent. Preserve field minimization and same-assignment authorization server-side.
- Patient DOB remains unavailable to Billing APIs and Web components, not merely hidden with CSS.
- Preserve Tenant/Hospital/Department constraints, audit denied attempts without demographics and exclude names/MRNs from logs, traces, metrics and exception telemetry.
- Do not expose encounter text, prescription content, diagnoses or chart sections through invoice and receipt endpoints.

## 5. Test requirements

Use deterministic synthetic users/patients only. Tests must cover:
- Both permissions present on one assignment at the same Hospital: Name + local MRN returned; DOB absent.
- Billing permission without identity permission: no patient identity returned.
- Identity permission without billing permission: no Billing identity lookup.
- Permissions split across two assignments: denied.
- Same Tenant but sibling Hospital: denied.
- Same Hospital but out-of-scope Department: denied.
- TenantAdmin with organization-admin permissions only: no patient identity or Billing access.
- Cross-Tenant access: denied.
- Empty, loading, retryable failure, pagination and stale-response cases without leaking prior patient identity.

## 6. Explicitly not approved

This decision does not approve:
- No new default patient-identity or billing permission grants are made by this decision. Existing baseline role mappings are preserved unchanged; TenantAdmin receives neither capability. Any new role or assignment must be explicitly approved and tested.
- DOB display or demographic exports.
- Cross-Hospital or cross-CareFacility patient discovery/ledger consolidation.
- Deposits, refunds, payment allocation, statutory invoices, GST/tax, reconciliation, insurance or payer workflows beyond existing separately approved contracts.
- Real-patient use before appropriate hospital finance/privacy review and Local real-identity acceptance.

**Current implementation rule:** record this as the target contract. Keep current Billing UI identity-minimized until the API permission and same-assignment tests are implemented and verified. Do not change role grants as part of documentation approval.
