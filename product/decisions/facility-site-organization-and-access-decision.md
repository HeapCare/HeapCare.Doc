# Facility Site, Operating Facility and Patient-Access Decision Worksheet

**Status:** Option C target architecture approved by the product owner on 2026-12-07. This approves the target model, not an immediate schema migration, scope grant or breaking API change.  
**Decision authority:** HeapCare product owner approved Option C target architecture on 2026-12-07. No pilot-hospital, clinical, finance or external privacy approver is currently appointed; detailed operational rules remain provisional.  
**Related:** ADR-006, ADR-018, ADR-019, HeapCare.Doc #198, HeapCare.Doc #200, TenantAdmin decision worksheet.  
**Source snapshot:** HeapCare.Api persistence and service contracts on `main`, reviewed 2026-11-30.

## 1. Decision required

HeapCare has accepted that a **Tenant represents the customer / hospital organization**, not one physical hospital. A Tenant may operate one hospital, multiple hospitals, branches, campuses and clinics.

The remaining design decision is how to represent:

- The organization that owns a care episode, patient registration, MRN policy, invoice and clinical record.
- The physical place where a service is delivered.
- The hospital-specific capabilities that a location may operate, such as wards, beds and inpatient admissions.
- The organization/site/department scope through which a staff member is authorized.

These concepts must not be collapsed into one overloaded Hospital row. A clinic can be an outpatient care location without being a physical hospital or inheriting inpatient capabilities.

## 2. Source-verified current model

The API currently has:

- Tenant as the customer/account and top-level data-isolation boundary.
- Hospital as a tenant-owned physical hospital.
- Department → Ward → Room → Bed below Hospital.
- HospitalPatientRegistration linked to a Patient and a Hospital; an existing Hospital registration is required for current patient-facing workflows.
- Patient master records tenant-owned; patient identifiers/MRN carry HospitalId and are tied to a hospital registration.
- Staff assignments, provider availability, appointments, queue/encounters and billing records carry HospitalId, and many also carry DepartmentId.
- Inpatient admissions and bed placements are hospital-scoped with composite Tenant/Hospital/facility constraints.
- Membership scopes currently support Tenant, Hospital and Department. FacilitySite scope is not implemented.
- The HospitalId is embedded in API routes, DTOs, data relationships, audit/resource ownership and tests.

Therefore, adding a site table or label alone does not make a clinic a first-class operational boundary. Conversely, treating every site as a Hospital would give clinics hospital-only concepts such as wards and beds and would obscure who owns registrations and invoices.

## 3. Concepts to keep separate

### Tenant — customer organization

- Owns the commercial/customer relationship and the top-level isolation boundary.
- May own multiple operating facilities and many physical sites.
- Holds organization-wide configuration and memberships.
- Tenant-wide membership does not automatically grant patient, clinical, financial or workforce access.

### CareFacility / Operating Facility — proposed operational owner

A proposed concept representing a distinct care-delivery and operational owner. It is the candidate owner for patient registration, MRN policy, encounters, appointments, queues, billing and operational reporting.

Proposed kinds for evaluation:

- **Hospital** — supports approved outpatient and inpatient capabilities.
- **Clinic** — supports approved outpatient capabilities; no wards/beds/IPD unless separately approved.
- Additional kinds only when a real operational use case requires them.

The current Hospital entity may remain the Hospital specialization/compatibility representation during migration. Do not rename or replace current identifiers in an initial migration.

### FacilitySite — proposed physical location

A physical place where a CareFacility operates or delivers services.

Candidate attributes for evaluation:

- TenantId and stable SiteId.
- Site kind: Hospital (primary location), Campus, Branch or Clinic.
- Name, tenant-unique code, normalized address and time zone.
- Optional ParentSiteId constrained to the same Tenant.
- Lifecycle and effective dates.
- Explicit association to one operational CareFacility or, where approved, several care facilities that share a physical campus without sharing their data.
- Capability metadata for services actually delivered at the location.

A site hierarchy is for location and operations. It must not, by itself, grant patient access, staff access, billing consolidation or permission inheritance.

### Department and service

A Department is an organizational/service unit. It may be delivered at one or more physical sites only if the service ownership and staff coverage are explicitly modelled. Do not assume a Department can be moved between sites without addressing its appointments, encounters, staffing, billing and audit history.

### Hospital capabilities

Wards, rooms, beds and inpatient episodes remain hospital-specific capabilities. A Clinic site must not acquire them merely because the existing API expects HospitalId.

## 4. Options considered

### Option A — Site is only a label under the existing Hospital

- Keep Hospital as the only operational boundary.
- Add campus/branch/location labels under a Hospital.
- Patient registration, MRN, staffing, scheduling, billing and IPD continue to belong to the parent Hospital.

**Advantages:** smallest initial change; preserves current contracts and access rules.

**Limitations:** cannot represent a genuinely independent clinic with its own patient-registration, MRN, staff, appointment and billing boundary. It only describes locations of an existing Hospital.

**Use only when:** the pilot's branches and clinics are service locations of an existing Hospital and are not independent operating/customer units.

### Option B — Treat every physical site as a Hospital

**Not recommended.** This makes clinics look like hospitals, introduces hospital-only ward/bed semantics where they do not apply, and obscures operational ownership. It also creates a misleading API/domain contract.

### Option C — FacilitySite plus a distinct CareFacility operational boundary

**Recommended target for detailed design, subject to pilot approval.**

- Tenant owns CareFacilities and FacilitySites.
- A CareFacility owns registrations, MRN policies, appointments/queues, encounters, invoices and other operational records.
- A CareFacility operates at one or more FacilitySites.
- FacilitySites describe where care happens; they do not automatically own or expose records.
- Hospital is a CareFacility kind with inpatient capabilities. Clinic is a CareFacility kind with outpatient capabilities by default.
- A branch/campus is a physical FacilitySite associated with the relevant CareFacility. If a location hosts a separately operated clinic, that clinic is a separate CareFacility at the same physical site with independent access and financial boundaries.
- A one-to-one compatibility mapping preserves each current Hospital as a Hospital-kind CareFacility and gives it a primary Hospital-type FacilitySite.

This option separates operational ownership from physical location and supports independent clinics without representing them as fake hospitals. It is a target architecture, not approval for immediate schema changes.

## 5. Recommended staged target model

```text
Tenant (customer organization)
  ├── CareFacility: Hospital A
  │     ├── FacilitySite: Main Hospital
  │     ├── FacilitySite: Campus East
  │     ├── FacilitySite: Branch North
  │     └── Departments / Wards / Rooms / Beds (hospital capabilities)
  │
  ├── CareFacility: Hospital B
  │     └── FacilitySite: Hospital B Main
  │
  └── CareFacility: Clinic C
        ├── FacilitySite: Clinic C Main
        └── Outpatient services (no IPD/bed capability by default)
```

A shared physical campus could host more than one CareFacility only with explicit ownership, staffing, patient-registration, billing and authorization decisions. A parent/child site relationship is not a shared-record relationship.

### Compatibility mapping

For every existing Hospital:

1. Preserve its TenantId and HospitalId.
2. Add exactly one CareFacility of kind Hospital and a primary FacilitySite of kind Hospital (or an equivalent compatibility mapping approved by design review).
3. Preserve existing Department, Ward, Room, Bed, PatientRegistration, MRN, Appointment, Encounter, Invoice, Payment and IPD references.
4. Keep current HospitalId routes/contracts working during the migration.
5. Compare pre/post effective authorization and resource ownership. Any change in visibility or financial ownership is a blocker.

Do not add a FacilitySite scope or replace HospitalId across all modules in one migration.

## 6. Patient identity, registration and MRN boundaries

Recommended default:

- Keep one Tenant-owned Patient master record.
- A patient receives a registration at the CareFacility where the care relationship is established.
- Existing HospitalPatientRegistration remains the compatibility representation for Hospital CareFacilities.
- MRN is unique within the approved CareFacility registration boundary, preserving existing hospital-local MRNs.
- FacilitySite may be recorded as the service-delivery location for an appointment/encounter/visit; changing physical site does not silently create a new patient or MRN.
- A registration at one CareFacility does not automatically authorize staff at another CareFacility to search for or view the patient's identity or history.
- Cross-facility patient discovery or clinical sharing requires a separately modelled, auditable access relationship and an explicit permission/scope check. Cross-Tenant matching/sharing remains denied by default.

A site-only location model can be chosen for a pilot only when the hospital confirms that branch/clinic operations share the same CareFacility registration and ownership boundary.

## 7. Staff, appointments, clinical, billing and IPD boundaries

### Staff and providers

- Staff profiles remain tenant-owned; effective-dated staff/provider assignments must target the CareFacility and, where applicable, specific FacilitySites/Departments.
- Temporary cross-site coverage requires an explicit, time-bounded assignment and audit attribution.
- A profile existing in a Tenant does not grant access to every CareFacility in that Tenant.

### Scheduling, queue and encounters

- Provider availability, appointment, queue and encounter should record the CareFacility that owns the operational workflow and the FacilitySite/Department where the service is delivered.
- Visibility requires permission and the corresponding CareFacility/Site/Department scope on the same role assignment.
- A hospital-wide role must not automatically cover sibling CareFacilities or independent clinics.

### Billing and reporting

- Invoices and payments belong to the CareFacility that owns the service/visit; the FacilitySite is delivery/location context.
- Catalogue ownership, tax/legal entity, receipt numbering, payer contracts, refunds and financial consolidation must be separately decided.
- Tenant-level reporting may aggregate across CareFacilities only for explicit finance permissions and approved reporting purposes. Aggregation is not a data-access grant.
- Do not create cross-facility ledger access through a Tenant scope alone.

### IPD capabilities

- Inpatient admissions, wards, rooms and beds attach only to a CareFacility explicitly approved for inpatient operation.
- A Clinic does not receive IPD or bed capabilities by default.
- Existing IPD permissions remain non-assignable and ungranted until issue #200's workflow/role decisions are approved.
- Cross-hospital transfer is not implied by a shared Tenant or site hierarchy.

## 8. Authorization and permission scope proposal

The existing Tenant, Hospital and Department scope semantics remain unchanged until a separately approved migration.

Evaluate explicit CareFacility and FacilitySite scopes:

- Tenant scope: organization-level configuration only for permissions that expressly support it; it does not imply clinical, patient, staff or financial visibility.
- CareFacility scope: only resources owned by that operating facility.
- FacilitySite scope: only operations and records explicitly associated with that site.
- Department scope: exact Department within its CareFacility and site context.
- No implicit parent/child or sibling inheritance.
- A multi-site operation must authorize each target resource under the relevant capability and the same assignment. Never combine a permission from one role assignment with a scope from another.
- A physical site shared by two CareFacilities does not combine their patient, staff, clinical or financial access.
- PlatformOperator remains a separate control-plane identity with no tenant patient/clinical access.

## 9. Pilot scenarios required before schema approval

The pilot owner must confirm the actual shape of each scenario:

| Scenario | Model question to validate | Required negative case |
|---|---|---|
| Single independent hospital | One Tenant, one Hospital CareFacility, one or more sites | A user from another Tenant cannot enumerate or access its data. |
| Multi-hospital organization | One Tenant, two Hospital CareFacilities | Hospital A assignment cannot read Hospital B patients, staff, appointments or invoices. |
| Hospital with campuses/branches | One Hospital CareFacility operating at multiple FacilitySites | Site-restricted user cannot access a sibling site unless explicitly assigned. |
| Independent clinic under the same organization | Separate Clinic CareFacility or service location under a Hospital? | Clinic user cannot access Hospital inpatient or unrelated hospital patient records. |
| Shared physical campus | One or several CareFacilities at one address? | Shared address/site does not grant access across CareFacilities. |
| Department at multiple sites | Shared Department or distinct site-specific Departments? | Assignment for Department A at Site 1 cannot access the same-named service at Site 2. |

## 10. Required decisions before acceptance

| Decision | Recommended default | Approval |
|---|---|---|
| Tenant remains the customer organization boundary | Accept; no HospitalGroup entity | Accepted |
| A Hospital is an operational CareFacility kind, not the Tenant | Accept | Product owner approved target 2026-12-07 |
| Branch/campus is a FacilitySite for a hospital that owns the care relationship | Accept for the initial model | Product owner approved target 2026-12-07 |
| Independent clinic is a separate outpatient CareFacility, not a Hospital row | Accept as target; no inpatient capability by default | Product owner approved target 2026-12-07 |
| One CareFacility can operate at multiple physical sites | Accept with explicit site assignments | Product owner approved target 2026-12-07 |
| One site may host multiple CareFacilities | Permit only with distinct ownership and access boundaries | Product owner approved target 2026-12-07 |
| Patient registration and MRN boundary | Per CareFacility; preserve existing Hospital-local MRNs | Product owner approved target 2026-12-07 |
| Patient discovery across CareFacilities | Deny by default; require explicit audited relationship/grant | Product owner approved target 2026-12-07 |
| Department across multiple sites | Require explicit modeling; do not infer shared access | Product owner approved target 2026-12-07 |
| Staff temporary coverage | Effective-dated site/facility assignment | Product owner approved target 2026-12-07 |
| Billing and reporting ownership | Invoices/payments per CareFacility; aggregation only with finance permission | Product owner approved target 2026-12-07 |
| Site scope inheritance | No implicit parent/child or sibling inheritance | Product owner approved target 2026-12-07 |
| IPD capability | Hospital CareFacility only, gated by issue #200 clinical/operational policy approval | Product owner approved architecture; IPD activation remains gated |


## 10A. Recorded product-owner decision — 7 December 2026

Option C is approved as the long-term target: a Tenant may own multiple operational CareFacilities (including independent Hospital and outpatient Clinic kinds), while FacilitySites model physical delivery locations. The following compatibility rules are mandatory:

1. Existing HospitalId identifiers, API routes, DTO fields, foreign keys and integrations remain supported during migration. No big-bang rename or breaking replacement is authorized.
2. Existing Hospital records map additively to Hospital-kind CareFacilities and primary Hospital sites. Preserve every existing TenantId/HospitalId and verify a one-to-one mapping before any module cutover.
3. Add CareFacility/Site identifiers incrementally; keep old contracts as compatibility adapters until all consumers are migrated, independently tested and rollback is proven.
4. A Clinic is outpatient-only by default. It receives no ward, bed or IPD capabilities unless a later product decision explicitly approves them.
5. A shared Tenant, parent site or physical address does not grant patient, staff, clinical or billing visibility across CareFacilities. Cross-facility access is denied unless a dedicated audited relationship and same-assignment authorization are implemented.
6. TenantAdmin can create/update organization and facility hierarchy, but cannot delete facilities. New site scopes are not auto-granted to existing memberships.

This target architecture approval does not decide pilot-specific site cardinality, shared-campus operations or clinical workflows beyond the conservative defaults above. Resolve detailed data relationships in source-backed design before schema migration. No production data migration is approved by this decision.

## 11. Migration and delivery sequence after approval

1. Record the pilot hierarchy and answers from Sections 9–10.
2. Finalize CareFacility/FacilitySite ownership, relationship cardinality and site capability rules in ADR-019.
3. Additive migration: introduce the site/operating-facility registry and map existing Hospital records without deleting or renaming HospitalId.
4. Add explicit scope types and authorization tests. Do not grant new Site/CareFacility scopes automatically to existing memberships.
5. Migrate one module at a time: patient registration/MRN, staff/provider assignment, availability/appointment/queue, encounters, billing and audit; keep IPD behind its separate approved gate.
6. Add Web organization/site administration only after the API contracts and permission matrix are accepted.
7. Complete PostgreSQL fresh-install/upgrade/reapplication, cross-tenant/cross-facility, cross-site, patient-sharing and financial-ownership tests.
8. Verify the representative pilot scenarios with Local real-Keycloak/PostgreSQL/browser acceptance.
9. Consider deprecating legacy HospitalId routes/contracts only in a separate release after all consumers are migrated and rollback is proven.

## 12. Guardrails

- Do not introduce a redundant HospitalGroup entity.
- Do not equate Tenant with one physical Hospital.
- Do not represent every Clinic or Branch as a Hospital row solely to reuse current API contracts.
- Do not treat a physical location or parent/child site relationship as an authorization boundary or data-sharing grant.
- Do not make Tenant-wide membership equivalent to unrestricted patient, clinical, staff or financial access.
- Do not change HospitalId contracts or runtime schema until the pilot decisions and rollback plan are approved.
- Do not grant IPD or clinical capabilities as a side effect of site work.

**Release rule:** this worksheet is a proposed target and approval record. It does not authorize runtime schema, permission, scope or patient-visibility changes.
