# TenantAdmin Permission and Delegation Decision Worksheet

**Status:** Product-owner direction approved on 2026-12-07 for the bounded role model below. Implementation may proceed behind fail-closed authorization and migration/test gates; this is not clinical approval or production activation.  
**Decision authority:** HeapCare product owner (direction approved 2026-12-07). No external medical, hospital-operations or privacy approver is currently appointed. Clinical activation remains separately gated.  
**Related:** ADR-020, ADR-019, HeapCare.Doc #228, HeapCare.Web #110, HeapCare.Api #160, HeapCare.Doc #198.  
**Source snapshot:** HeapCare.Api `TenantPermissionCatalog`, `TenantRoleAdministrationService`, `TenantMembershipAdministrationService`, and `TenantRoleAssignmentContext` on `main`, reviewed 2026-11-30.

## 1. Decision required

Define a first-class **TenantAdmin** role for the customer organization represented by a Tenant, without making that person a default patient-care, clinical, financial or workforce user.

A Tenant may operate one or more hospitals, branches, campuses and clinics. TenantAdmin should be able to administer the organization and its user access across the Tenant, while each person's operational work remains separately assigned and scoped.

This decision must settle two connected questions:

1. Which organization-administration permissions does TenantAdmin itself receive?
2. Which system roles may TenantAdmin delegate, and which roles require a separate clinical approval path?

Do not add TenantAdmin to the catalog, create an assignable role, change existing grants or expose first-TenantAdmin onboarding until the decision is approved and the required API/Local tests are merged.

## 2. Source-verified current implementation

### 2.1 Current tenant roles

The API currently defines five tenant system roles:

- `HospitalAdmin`
- `FacilityManager`
- `FacilityViewer`
- `PatientRegistrar`
- `ClinicalUser`

There is no TenantAdmin role in the current permission catalog. PlatformOperator is a separate platform identity and is not a sixth tenant role.

### 2.2 Current HospitalAdmin grant set

The current HospitalAdmin baseline includes:

- Facility hierarchy read, create/update and delete.
- `membership.manage` and the system-role assignment capability.
- Tenant-scoped audit read.
- Patient search/read, minimum identity read, registration and duplicate review.
- Patient-identifier/MRN read, assign and policy management.
- Staff profile/assignment read and manage.
- Availability, appointment and queue read/manage.
- Billing catalogue, invoice, payment and report permissions.

It does not receive the OPD encounter permissions by default; those are granted to ClinicalUser. This is a broad compatibility role, not a proposed TenantAdmin template.

### 2.3 Current role delegation rule

The current assignment-aware control plane evaluates requested permissions and target scopes on one active role assignment:

- A custom role can be created/delegated only when the actor's same assignment grants `membership.manage` plus every permission in that role, at a scope covering the requested target.
- A system role is handled differently: the actor's same assignment must grant `membership.manage` and `membership.role.assign.system` at a scope covering the target.
- `membership.role.assign.system` is marked non-assignable and system-only. It cannot be added through a tenant-custom role.

The current system-role assignment capability does not distinguish clinical from operational system roles. It can authorize assignment of any of the five current system roles, including ClinicalUser. The approved TenantAdmin model therefore requires the API #180 authority split before TenantAdmin can be activated.

### 2.4 Clinical consequence

ClinicalUser currently carries `encounter.read`, `encounter.manage`, `encounter.sign` and `encounter.amend`, in addition to its queue and minimum patient-identity access.

A TenantAdmin must not receive clinical encounter access merely to administer the organization. Equally, granting the current blanket system-role assignment capability to TenantAdmin would let it assign ClinicalUser without a separate professional-credential and hospital-privilege workflow.

The doctor identity / privilege / e-prescribing work remains separately gated under HeapCare.Doc #245, HeapCare.Api #179, HeapCare.Web #121 and HeapCare.Local #57. A role name or staff designation is not professional credential verification.

## 3. Recommended TenantAdmin responsibility

TenantAdmin is an **organization administrator**, not a universal hospital operator.

Recommended responsibilities:

- Read the Tenant's hospital and approved site structure.
- Create and update organization/facility hierarchy records within the Tenant.
- Invite, inspect, update, deactivate and reactivate tenant memberships within authorized scope.
- Assign approved non-clinical system roles within the Tenant's scope and the approved role allowlist.
- Review membership and role-assignment history through the existing access-history workflow.
- Configure non-clinical organization metadata only where the corresponding API permission and workflow are approved.

TenantAdmin should not automatically:

- Search, view, register or identify patients.
- Read or sign OPD encounters, prescriptions, diagnostic orders or other clinical content.
- Receive IPD permissions or bypass the IPD fail-closed gate.
- Create invoices, record payments, read financial reports or manage billing catalogues by default.
- Read or manage staff/provider personal profiles or professional credential evidence by default.
- Assign a clinical role or activate clinical privileges without the separate approved clinical workflow.
- Delete hospitals/sites or erase records; destructive operations need separate lifecycle and recovery policy.
- Impersonate users or enter a tenant through the PlatformOperator control plane.

## 4. Proposed permission matrix for review

The table is a recommendation for approval, not an active grant list.

| Permission / capability | Proposed TenantAdmin | Rationale / conditions |
|---|---|---|
| `facility.read` | Allow | Read the organization structure and its hospitals. |
| `facility.write` | Allow | Create/update hospitals and facility hierarchy; Tenant scope does not itself grant clinical access. |
| `facility.delete` | Deny | Deletion is critical and should remain a separate, lifecycle-governed operation. |
| `membership.manage` | Allow | Manage memberships and their role assignments within the Tenant's delegated scope. |
| `membership.role.assign.system` (current blanket capability) | **Do not grant** | It can assign ClinicalUser as well as non-clinical system roles. Split the capability before granting it to TenantAdmin. |
| Proposed `membership.role.assign.nonclinical-system` | Approve for design | System-only, non-assignable capability for an explicit allowlist of approved non-clinical system roles. |
| Proposed `membership.role.assign.clinical-system` | Not granted / future gate | Requires a separate medical-administration workflow and verified, effective-dated clinical privileges. |
| Custom role management | Conditional | Existing complete-set delegation may be used only for the permissions and scopes TenantAdmin itself holds. Do not let it create clinical or financial permission sets it does not hold. |
| Membership / assignment access history | Allow via existing membership authorization | Preserve actor, reason, before/after scope snapshots and pagination. |
| General `audit.read` | Defer / decide separately | Broad tenant audit export is not required merely to manage users; membership history is narrower. |
| Patient, encounter, prescription, diagnostic and IPD permissions | Deny | Separate patient-care and clinical roles/workflows. |
| Staff/provider read/manage and credential access | Deny by default | Separate workforce and professional-privilege governance. |
| Billing, invoice, payment and financial report permissions | Deny by default | Separate finance roles and financial segregation of duties. |

### Important system-role assignment split

The current blanket `membership.role.assign.system` is insufficiently granular for the proposed TenantAdmin boundary. Recommended design:

1. Add a distinct system-only, non-assignable capability for **non-clinical system-role assignment**.
2. Define its server-side allowlist explicitly. Candidate roles for review: HospitalAdmin, FacilityManager, FacilityViewer and PatientRegistrar. The final list must be approved, including whether TenantAdmin can assign another HospitalAdmin.
3. Keep ClinicalUser outside that allowlist until clinical profile linking, credential verification, hospital-specific privileges, expiry/revocation and audit have been accepted and implemented.
4. If a future clinical system-role assignment capability is required, make it a separate medical-administration authority. It must not be implied by TenantAdmin, HospitalAdmin, PlatformOperator or `membership.manage`.
5. Do not retain an unrestricted path through an older blanket grant after introducing the split. Plan a compatibility migration and explicit regression tests for existing HospitalAdmin assignments before changing current behavior.

This split is recommended because the current code checks only whether the caller has the blanket system-role assignment permission; it does not classify the target system role as clinical or non-clinical.

## 5. Scope and delegation model

Proposed TenantAdmin assignment scope: **Tenant**.

That scope means organization-level administration over permitted resources in that Tenant. It must not be interpreted as blanket access to all patient records, encounters, staff personal data, invoices or clinical workflows.

For every target membership, role assignment and facility mutation:

- Require an active Tenant, active membership and active/effective role assignment.
- Evaluate the required permission and resource scope on the same assignment.
- Require the target scope to be contained by the TenantAdmin's authorized Tenant scope.
- Never combine a permission from one assignment with a scope from another.
- Preserve existing Hospital and Department assignment semantics; no implicit sibling-site or patient-record sharing.
- Keep cross-Tenant access denied.
- Retain last-administrator and self-modification protections.

HospitalAdmin should remain able to administer only the hospitals/departments in its own delegated scopes. TenantAdmin may delegate HospitalAdmin or other approved roles only after the system-role allowlist and any additional approval requirements are approved.

## 6. Onboarding flow after approval

1. PlatformOperator creates a Tenant in Provisioning.
2. Platform onboarding creates an invitation for the first TenantAdmin using the approved role and Tenant scope.
3. The person accepts through the configured identity provider and verified OIDC issuer + subject.
4. The API creates/links the UserIdentity and TenantMembership, assigns TenantAdmin, and records the acceptance and audit lineage.
5. Tenant activation follows server-side preconditions.
6. TenantAdmin creates hospitals and departments, then invites hospital users and assigns approved roles/scopes.
7. Each invited user receives only the role assignments needed for their work; doctor identity and clinical privileges remain separate.

**Current limitation:** the existing platform onboarding provisions an already-existing OIDC identity as HospitalAdmin. Local invitation acceptance exists, but outbound email is `NotConfigured`. Do not claim the TenantAdmin invitation journey is implemented or that an email was sent until the role and delivery channel are approved and tested.

## 7. Required acceptance tests before enabling TenantAdmin

### Positive

- PlatformOperator creates a Tenant and invites the first approved TenantAdmin.
- TenantAdmin accepts through a real Keycloak OIDC flow and is linked by exact issuer + subject, never email alone.
- TenantAdmin creates/updates an allowed hospital and department within its Tenant.
- TenantAdmin invites a HospitalAdmin and assigns it to a specific hospital.
- HospitalAdmin sees/manages only its assigned hospital and departments.
- TenantAdmin can assign only the approved non-clinical system roles in the allowlist.
- Existing custom-role delegation remains bounded by the actor's same-assignment permissions and scope.

### Negative

- TenantAdmin cannot read/search/register patients or access patient identity/identifier routes solely because of Tenant scope.
- TenantAdmin cannot read/manage/sign/amend encounters, prescribe, create diagnostic orders or access IPD.
- TenantAdmin cannot read staff/provider personal data, credentials, invoices, payments or billing reports without a separate assignment.
- TenantAdmin cannot assign ClinicalUser through the non-clinical system-role capability.
- TenantAdmin cannot assign a custom role containing permissions outside its own delegated permission set.
- HospitalAdmin cannot access sibling hospitals or departments outside its assignment.
- PlatformOperator cannot use platform lifecycle authority as a shortcut to tenant clinical data.
- Cross-Tenant attempts, expired/inactive assignments, deactivated memberships and suspended tenants remain denied.
- Every privileged role/scope change retains actor, reason, before/after snapshot and audit transaction behavior.

### Migration and release

- Fresh PostgreSQL install, populated upgrade, migration reapplication and EF model-drift checks pass.
- Existing users' effective access is compared before and after the capability split.
- API integration tests cover role allowlists and scope non-borrowing.
- Web component and browser tests cover the onboarding path and denied states.
- Local real-Keycloak/PostgreSQL full-stack tests cover PlatformOperator, TenantAdmin and HospitalAdmin, using synthetic records only.
- Do not remove legacy membership columns or rewrite existing role grants in the same change as TenantAdmin introduction.

## 8. Decisions for product/security/hospital owners

| Decision | Recommended default | Approval |
|---|---|---|
| TenantAdmin can create/update hospital hierarchy | Yes; no delete permission | Product owner approved 2026-12-07 |
| TenantAdmin can deactivate/reactivate memberships | Yes, with reasoned audit and last-admin protection | Product owner approved 2026-12-07 |
| TenantAdmin can assign HospitalAdmin | Yes, within the Tenant boundary, but the resulting assignment is Hospital-scoped (never Tenant-wide) | Product owner approved 2026-12-07 |
| TenantAdmin can assign PatientRegistrar / FacilityManager / FacilityViewer | Yes, through the approved allowlist and only within Tenant/resource scope | Product owner approved 2026-12-07 |
| TenantAdmin can assign ClinicalUser | No; separate medical-privilege authority required | Product owner approved 2026-12-07 |
| TenantAdmin can create custom roles | Only within its own grant set and explicit delegation policy | Product owner approved 2026-12-07 |
| TenantAdmin can view general audit export | Not by default; narrower membership history is available | Product owner approved 2026-12-07 |
| TenantAdmin can read staff/financial data | No by default; separate assignments required | Product owner approved 2026-12-07 |
| Who can invite the first TenantAdmin | PlatformOperator through an audited, single-use invitation | Product owner approved 2026-12-07 |
| Last TenantAdmin recovery / break-glass | Must be separately specified and audited | Pending |
| Outbound invitation delivery | Local development hand-off remains; external delivery needs separate approved configuration | Pending |


## 8A. Recorded product-owner decision — 7 December 2026

The product owner approved this bounded model:

- TenantAdmin is Tenant-scoped and receives organization/membership administration only. It does not receive patient identity/search, clinical/encounter/IPD, staff credential, billing, invoice, payment or financial-report permissions by default.
- facility.delete remains denied.
- TenantAdmin may delegate HospitalAdmin, FacilityManager, FacilityViewer and PatientRegistrar within its own Tenant boundary using a system-role allowlist. ClinicalUser is excluded.
- A delegated HospitalAdmin assignment must name one Hospital. To administer multiple Hospitals, create separately scoped assignments; do not make HospitalAdmin Tenant-wide.
- The existing HospitalAdmin role currently has a broader compatibility grant set that includes patient-identity and billing capabilities. Assignment of HospitalAdmin therefore delegates those existing capabilities within the selected Hospital. This is distinct from granting them to TenantAdmin. Any future narrowing of HospitalAdmin must be a separately tested, privilege-preserving redesign; do not silently change existing users.
- A dedicated split between operational/non-clinical system-role assignment and clinical system-role assignment is a prerequisite before TenantAdmin can be activated. No clinical role assignment or privilege activation is authorized.

This is product-owner approval of the design and engineering target only. It does not substitute for medical, hospital-operation, privacy/legal or production approval. Outbound invitation email, password-recovery delivery and last-administrator break-glass policy remain unresolved.

## 9. Delivery sequence once approved

1. Record the approved answers and update ADR-020 / the permission matrix.
2. Add the system-role assignment allowlist or split non-clinical and clinical system-role assignment permissions. Preserve existing grants until an explicit migration is approved.
3. Add TenantAdmin as a code-governed system role with the approved narrow grant list; keep its default scopes tenant-wide.
4. Add migration and rollback tests, API allowlist tests, delegation and denial tests, and audit coverage.
5. Update platform onboarding to invite the first TenantAdmin and activate only after verified acceptance and server-side preconditions.
6. Update the Web directory and invitation workspace to explain role/scope effects and current delivery status.
7. Complete Local real-Keycloak/PostgreSQL/browser acceptance for PlatformOperator, TenantAdmin and delegated HospitalAdmin workflows.
8. Keep clinical role assignment and the doctor credential/privilege workflow separately gated.

**Release rule:** until the decisions are approved and the tests pass, keep TenantAdmin unimplemented/unassignable and retain the existing role grants. This worksheet does not authorize runtime changes.
