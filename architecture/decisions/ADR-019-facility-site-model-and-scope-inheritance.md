# ADR-019: Facility Sites, Branches and Clinic Scope

- **Status:** Accepted target architecture (Option C), approved by the product owner on 2026-12-07. Implementation is additive and staged; pilot-specific operating procedures and module cutovers remain separately gated.
- **Date:** 2026-11-28
- **Decision owners:** HeapCare Product & Engineering with hospital operations, clinical and finance stakeholders.
- **Related:** [ADR-006: Tenant, Organization and Patient Data Boundaries](ADR-006-tenant-organization-patient-boundaries.md), [ADR-018: Inpatient ADT and Bed-Management Boundaries](ADR-018-inpatient-ADT-bed-management-boundaries.md), HeapCare.Doc issue #198, and the [Facility Site, Operating Facility and Patient-Access Decision Worksheet](../../product/decisions/facility-site-organization-and-access-decision.md).

## Context

The accepted customer boundary is **Tenant = hospital organization/customer account**. A Tenant may operate one or multiple physical hospitals and may also operate branches, campuses and clinics. A Tenant is not equivalent to one physical hospital. No separate `HospitalGroup` aggregate is required.

The current `Hospital` entity has a narrower, important meaning: it is a physical hospital and owns the existing Department → Ward → Room → Bed hierarchy. The current implementation is already tenant-aware and supports multiple Hospital records under one Tenant.

Source inspection on 2026-11-28 found that `HospitalId` is embedded throughout existing operational contracts and persistence:
- `HospitalPatientRegistration` is hospital-scoped and is the prerequisite for patient-facing workflows.
- `StaffAssignment` stores HospitalId and optional DepartmentId.
- Provider availability and appointments store HospitalId and DepartmentId.
- Billing catalogue, invoices, invoice lines and payments carry HospitalId; invoices and many related rows also carry DepartmentId.
- Inpatient admissions and bed placements are hospital-scoped with composite tenant/facility constraints.
- Membership scope types currently support Tenant, Hospital and Department only.
- Departments own Wards, Rooms and Beds, so a clinic cannot safely be represented as an ordinary Hospital row without inheriting hospital-only concepts.

A site model therefore cannot be a display label or a cosmetic rename. It affects patient registration and visibility, staffing, scheduling, clinical access, billing/reporting, audit and the existing API route contracts.

## Problem to solve

Introduce explicit physical operating locations without changing the meaning of Tenant or silently broadening access. A site may represent a hospital, campus, branch or clinic. Some sites may be children of a hospital; an independently operated clinic may be a top-level site within the same Tenant. The final design must express these cases rather than forcing every site into the Hospital entity.

## Options considered

### Option A — Treat every site as a Hospital

**Not recommended.** This would make a clinic appear to be a physical hospital, create hospital-only hierarchy assumptions, and obscure which sites can admit inpatients or own beds. It would also make hospital registrations, billing and analytics indistinguishable from site registration and reporting.

### Option B — Keep Hospital as the organization boundary

**Rejected.** This conflicts with the accepted customer model. A single hospital organization may operate several hospitals and sites under one customer account; using Hospital as the tenant boundary would force account duplication or later data consolidation.

### Option C — Separate operational CareFacility and physical FacilitySite (Accepted target architecture)

**Accepted by the product owner on 2026-12-07.** Introduce a Tenant-owned CareFacility as the operational owner of a care relationship and a Tenant-owned FacilitySite as a physical delivery location. Existing Hospital remains the physical-hospital and inpatient hierarchy compatibility aggregate. During staged migration, each existing Hospital maps to one Hospital-kind CareFacility and one primary Hospital-kind FacilitySite without changing any HospitalId contract. A CareFacility may operate at multiple FacilitySites, and a shared physical site may host multiple CareFacilities only when their operational and data boundaries remain separate.

An independent Clinic is a separate outpatient-only CareFacility by default; it is not represented as a Hospital row and receives no ward, bed or IPD capability automatically. Branches and campuses are FacilitySites associated with the appropriate CareFacility. The linked [Facility Site, Operating Facility and Patient-Access Decision Worksheet](../../product/decisions/facility-site-organization-and-access-decision.md) records the approved defaults and remaining pilot-specific decisions.

## Accepted target concepts

### Tenant

- Remains the customer-account and top-level data-isolation boundary.
- Owns users/memberships, site registry records and tenant-wide administrative configuration.
- Tenant-wide membership does **not** automatically grant unrestricted access to every patient's clinical information or every site's operations.

### CareFacility

A Tenant-owned operational owner for a distinct care-delivery relationship. The initial target kinds are Hospital and independent outpatient Clinic. A Hospital-kind CareFacility preserves the existing HospitalId compatibility relationship; a Clinic does not become a Hospital and receives no inpatient capability by default. A CareFacility owns registration/MRN policy, encounters, appointments, queues, billing and operational reporting, and may operate at multiple physical sites.

### FacilitySite

A Tenant-owned record representing a physical care-delivery location.

Potential attributes for evaluation:
- Stable site identifier and TenantId.
- Site type, initially considering Hospital, Campus, Branch and Clinic.
- Display/legal name and a Tenant-unique normalized code.
- Optional ParentSiteId for an explicit site hierarchy.
- Active/inactive lifecycle, effective dates and time zone.
- Structured address and operational contact references, with appropriate privacy controls.
- Optional capability flags or related capability records for outpatient services, inpatient beds and other explicitly supported functions.

Parent relationships must remain within one Tenant. A site hierarchy must not imply patient sharing, staff access, billing consolidation or permission inheritance unless those rules are independently defined.

### Hospital

- Retains its current meaning as a physical hospital and continues to own the inpatient bed hierarchy during the compatibility phase.
- Each current Hospital maps additively to exactly one Hospital-kind CareFacility and one primary Hospital-kind FacilitySite; preserve the HospitalId compatibility link.
- A Clinic or Branch must not become a Hospital merely to reuse existing APIs.
- The eventual relationship between a Hospital and its sites must distinguish the hospital's clinical/operational authority from the location where a service is delivered.

### Departments and care capabilities

A Department must eventually be associated with the site where the service is delivered. A site may have outpatient departments without having inpatient beds. Bed, ward and room capabilities remain restricted to a site/hospital explicitly approved for inpatient operations.

The design must distinguish:
- A hospital department that operates across multiple campuses.
- A department that exists only at one site.
- A standalone clinic service that is not a department of a physical Hospital.

Do not settle this distinction by adding optional foreign keys without defining uniqueness, parentage and scope rules.

## Patient identity and registration

The accepted target defaults are:

- Keep one Tenant-owned Patient master; do not create a duplicate Patient per site.
- Patient registration and MRN ownership are per CareFacility. Existing HospitalPatientRegistration remains the compatibility representation for Hospital CareFacilities during migration.
- FacilitySite records the physical service-delivery location; moving a care encounter between physical sites does not silently create a duplicate Patient or MRN.
- MRN uniqueness is scoped to the owning CareFacility. Existing hospital-local MRNs must remain stable through migration.
- Registration at one CareFacility does not authorize staff at another CareFacility to discover or view the patient's identity, clinical record or history.
- Cross-CareFacility patient discovery or clinical sharing is denied by default. Any exception requires a separately modelled, auditable access relationship and an explicit same-assignment permission/scope check. Cross-Tenant matching or sharing remains denied by default.

## Staff, appointments, billing and audit

The target model must explicitly represent:
- Staff assignments and temporary coverage at one or more sites, including effective dates and the scope of allowed duties.
- Provider availability and appointments at the site where the service is delivered.
- Queue and encounter site context and resource visibility.
- Whether billing catalogues and invoices are site-specific, hospital-specific or centrally configured with explicit reporting ownership.
- Audit metadata that includes the relevant Tenant, Hospital (where applicable), FacilitySite, resource and validated actor without copying patient names or clinical details into audit payloads.

Reports may aggregate across sites only through explicit tenant-level permissions and defined financial/clinical ownership. Aggregation is not an authorization grant.

## Authorization boundary

The existing Tenant, Hospital and Department scope contracts remain unchanged during the initial registry migration. Do not automatically migrate or grant new CareFacility/FacilitySite scopes to existing roles.

The target requires explicit CareFacility, FacilitySite and (where applicable) Department authorization at the resource/service boundary. A physical site association or parent/child relationship is descriptive and grants no access. Parent/child and sibling inheritance are not implicit. Tenant scope is valid only for permissions explicitly designed for organization-level configuration or reporting; it is not a patient or clinical visibility grant.

Required rules:
1. Tenant isolation remains mandatory.
2. Site access is explicit and checked at the service/resource boundary.
3. Department-scoped access is constrained to that department and site.
4. Hospital-wide access does not automatically include standalone clinics or sibling hospitals.
5. Cross-site patient visibility requires a separately modelled, auditable grant or relationship.
6. PlatformOperator remains a separate global identity and receives no implicit tenant clinical access.
7. Caller-supplied claims cannot create a site membership or permission.

## Backward-compatible migration approach

Implement Option C as separate, reviewable increments:

1. **Model and inventory:** confirm site types, parentage, hospital-to-site mapping, registration semantics, scope inheritance and capability rules with a pilot organization.
2. **Additive site registry:** introduce FacilitySite and Tenant-scoped constraints without removing or renaming current HospitalId fields. Backfill one Hospital-type site per existing Hospital and preserve historical identifiers.
3. **Scope and authorization:** add site membership contracts and positive/negative tests. Do not grant new site scopes to existing roles automatically.
4. **Module-by-module site context:** add site references and compatible query/resource checks to departments, staff assignments, patient registrations, appointments/queues, encounters, billing and audit. Keep existing Hospital APIs functional during the expansion period.
5. **Pilot verification:** test one single-hospital organization, one multi-hospital organization, one hospital with campus/branch locations and one independently operated clinic. Verify patient discovery, cross-site denials, staff coverage, schedules, billing ownership and audit trails.
6. **Contract transition:** only after consumers are migrated and data verified, decide whether any legacy HospitalId API or persistence contracts can be deprecated. Do not delete/rename identifiers as part of the initial expansion.

Every schema step requires EF model snapshot updates, fresh-install and upgrade migration rehearsal, PostgreSQL integration tests, tenant/site isolation tests and Local real-Keycloak verification. No destructive migration is implied by this proposal.

## Remaining pilot and operating decisions before production activation

The product owner has approved the target defaults recorded in the [Facility Site, Operating Facility and Patient-Access Decision Worksheet](../../product/decisions/facility-site-organization-and-access-decision.md). Remaining pilot-specific work concerns actual site cardinality, whether any Department operates across multiple sites, the operating process for temporary cross-site staff coverage, legal/financial ownership for invoice numbering and reporting, and any approved Clinic service capabilities. Any deviation from the target defaults requires a separately recorded product and relevant operations/clinical/privacy/finance decision.

- The pilot Tenant's actual Hospital, independent Clinic, campus, branch and shared-physical-campus cardinality.
- Whether any Department genuinely operates across multiple sites and how its staffing, schedules, encounter ownership and audit context are represented.
- The approval, effective-date, expiry and revocation process for temporary cross-site staff coverage.
- Legal/financial ownership for invoice numbering, tax entity, receipts, refunds, catalogue ownership and cross-CareFacility reporting.
- The explicit service capabilities that a pilot Clinic or Branch may operate; IPD remains Hospital-only and separately gated.
- Named hospital operations, clinical governance, privacy/security and finance approvers before enabling production patient/clinical workflows or any exception to the default access boundaries.

The worksheet's target defaults are accepted; this section is only for pilot-specific operating detail and any explicitly requested deviation. Any deviation requires a separately recorded product and relevant operations, clinical/privacy or finance decision.

## Guardrails

- Do not introduce a redundant HospitalGroup entity.
- Do not equate Tenant with one physical Hospital.
- Do not represent every Clinic or Branch as a Hospital row solely to reuse existing API contracts.
- Do not make Tenant-wide membership synonymous with unrestricted clinical access.
- Do not infer patient, staff, appointment, billing or audit sharing from parent/child site relationships.
- Preserve existing HospitalId routes, DTOs, foreign keys and integrations throughout the staged migration. Do not cut over module ownership or enable new access scopes until the compatibility mappings, migration, rollback and positive/negative authorization tests are independently verified.

## Current implementation status

The Option C target architecture was approved by the product owner on 2026-12-07. On 2026-12-08, API PR #218 introduced the first additive CareFacility/FacilitySite persistence slice, including Hospital-to-CareFacility and primary-site backfill, with no FacilitySite authorization scope, patient-sharing behavior or module cutover. API exact-head build/tests, Docker integration and PostgreSQL migration rehearsal passed. Local PR #115 is validating the exact API merge candidate with real Keycloak and PostgreSQL; it remains a merge gate until the full-stack run succeeds.

HeapCare.Doc issue #198 remains open for phased module cutovers, pilot-specific operating details, cross-site authorization implementation and production acceptance. The initial registry does not make independent Clinics operational or grant patient, staff, clinical or billing access across sites.
