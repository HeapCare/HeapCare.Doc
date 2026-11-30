# User-Management Redesign — Execution Plan

**Status:** M0 baseline documented, M1 complete, M2 complete; M3 provider administration and tenant invitations are now in implementation; M4–M6 remain pending.  
**Owner:** HeapCare Product & Engineering.  
**Primary repositories:** HeapCare.Api, HeapCare.Web, HeapCare.Local and HeapCare.Doc.  
**Architecture decision:** [ADR-020 — User Identity, Tenant Membership and Scoped Role Assignments](../architecture/decisions/ADR-020-user-identity-membership-and-scoped-role-assignments.md).  
**Related tracked work:** HeapCare.Doc #198 (facility sites), #197 (deferred production readiness).

## GitHub tracking

- **Architecture epic:** [HeapCare.Doc #228](https://github.com/HeapCare/HeapCare.Doc/issues/228)
- **Compatibility inventory:** [engineering/user-management-compatibility-inventory.md](user-management-compatibility-inventory.md) — API/Web dependency map for current identity, role, scope and authorization consumers.
- **M2 authorization contract:** [engineering/assignment-aware-authorization-contract.md](assignment-aware-authorization-contract.md) — permission and resource scope must be evaluated together on the same active role assignment.
- **Current operation/permission map:** [engineering/operation-permission-route-matrix.md](operation-permission-route-matrix.md) — endpoint-level route policies and canonical permission codes across the existing API modules.
- **API identity and role-assignment migration:** [HeapCare.Api #159](https://github.com/HeapCare/HeapCare.Api/issues/159) — closed as completed after M1/M2 API and integrated Local acceptance.
- **API identity lifecycle and invitations:** [HeapCare.Api #160](https://github.com/HeapCare/HeapCare.Api/issues/160)
- **Web administration workflows:** [HeapCare.Web #110](https://github.com/HeapCare/HeapCare.Web/issues/110)
- **TenantAdmin permission/delegation decision:** [TenantAdmin permission and delegation decision worksheet](../product/decisions/tenant-admin-permission-and-delegation-decision.md) — proposed least-privilege role and required split between non-clinical and clinical system-role assignment; no runtime grants are authorized.
- **Local real-Keycloak and migration acceptance:** [HeapCare.Local #51](https://github.com/HeapCare/HeapCare.Local/issues/51)
- **M3 invitation/provider contract:** [Tenant Invitation and Provider Lifecycle Implementation Plan](tenant-invitation-and-provider-lifecycle-implementation-plan.md)
- **FacilitySite dependency:** [HeapCare.Doc #198](https://github.com/HeapCare/HeapCare.Doc/issues/198) — see the [Facility Site, Operating Facility and Patient-Access Decision Worksheet](../product/decisions/facility-site-organization-and-access-decision.md) for proposed CareFacility/FacilitySite boundaries, patient-registration/MRN ownership and pilot approval scenarios.
- **Portfolio overview:** documented low-priority requirement in ADR-020; intentionally not an implementation issue in the current critical path.

## Objective

Evolve HeapCare's existing OIDC, tenant membership and persisted RBAC foundation so one identity can belong to multiple healthcare organizations and hold multiple independently scoped roles within each organization. Preserve tenant isolation and current effective access during migration.

This is a local-first engineering initiative. Do not select/configure production identity providers, domains, paid services or production infrastructure as part of this work.

## Current verified baseline

- OIDC issuer + subject is the external identity key; email is not used as an identity key.
- TenantMembership currently owns one Role and membership-level Tenant/Hospital/Department scopes.
- A unique tenant + issuer + subject membership allows one identity to join multiple Tenants.
- Tenant roles and permissions are persisted, including custom roles, delegated grants and role-change audit.
- PlatformOperator is a separate global identity and is not a tenant membership.
- Platform tenant lifecycle and initial-admin provisioning exist, but the initial administrator must already have a provider identity.
- No identity-provider invitation, enable/disable, password-recovery or session-revocation application integration is present in the inspected implementation.
- ADR-019 proposes FacilitySite; it is not accepted and no site schema/scope is implemented.

## Milestones and work breakdown

### M0 — Architecture and migration baseline

**Status: Source-backed baseline documented; final discovery remains continuous.**

- [x] Inspect current API identity, membership, scope, role, permission and platform-operator implementation.
- [x] Inspect current Web feature areas for membership and platform administration.
- [x] Record the initial source-backed compatibility inventory for the request-time authorization chain, persistence, endpoints and Web screens.
- [x] Confirm no open PRs in Api, Web, Local or Doc at the start of this workstream.
- [x] Merge ADR-020 and the execution plan in HeapCare.Doc PR #229.
- [x] Create linked implementation issues in the affected repositories.
- [ ] Complete the exhaustive reader/writer reference scan for every legacy membership Role and membership-level scope use; continue updating it as code changes.
- [x] Define the initial assignment-aware authorization invariant and privilege-preserving backfill contract in the M2 design document.
- [x] Map current endpoint policies to canonical permission codes in the operation/permission route matrix.

**Exit:** proposed target model, source-backed reader/writer inventory, route/permission matrix and migration/backfill invariants are documented. ADR-020 and M2 contract remain proposed pending product/security review. Keep the inventory current whenever new endpoints or services are added.

### M1 — Global identity registry and membership association

**Status: Complete.**

**API evidence:** HeapCare.Api PR #161 merged as `7adf40d014582f29d1a88bb80fd60ddcc2b702f8`. Exact-head API CI run [#46171317470](https://github.com/HeapCare/HeapCare.Api/actions/runs/46171317470) passed 12/12 unit tests and 276/276 PostgreSQL integration tests plus the EF model-drift guard. Docker Integration Verification [#46171317462](https://github.com/HeapCare/HeapCare.Api/actions/runs/46171317462) passed. PostgreSQL Migration Rehearsal [#46171317451](https://github.com/HeapCare/HeapCare.Api/actions/runs/46171317451) passed populated-database upgrade and fresh installation.

**Integrated Local evidence:** HeapCare.Local PR #52 merged as `111f933f624c8dc0c60b86f18b4f532e2515a53c`. Exact-head full-stack run [#46175082165](https://github.com/HeapCare/HeapCare.Local/actions/runs/46175082165) passed both jobs: nine-service Compose startup/telemetry, real Keycloak-issued identity and persisted multi-tenant acceptance, PostgreSQL logical backup and isolated restore, Chromium Authorization Code + PKCE, Firefox/WebKit six-role accessibility, and cleanup of all ephemeral containers, volumes and CI-only secrets. The real-Keycloak acceptance verified that one issuer/subject can be a PlatformOperator and an explicitly provisioned FacilityViewer in Tenant A, while receiving no Tenant B membership and no patient, clinical or IPD privilege expansion.

**Browser-fixture support:** HeapCare.Web PR #111 merged as `5f874752f230d210d63dcc6a65ac2a7b2a836cfe` to verify the separate PlatformOperator and tenant workspaces. PR #112 merged as `520ec89b048958cf253a5823ee011a6483abdf46` to use the dedicated appointment-cancellation local date in the browser fixture while preserving the original booking date.

**Repositories:** HeapCare.Api; HeapCare.Local.

- [x] Add UserIdentity keyed by validated OIDC issuer + subject.
- [x] Add explicit identity links from TenantMembership and PlatformOperator.
- [x] Preserve current identity mappings by exact issuer + subject; never merge by email.
- [x] Keep current issuer/subject columns temporarily for compatibility and diagnostics.
- [x] Add unique issuer/subject, composite identity foreign keys and restrictive delete constraints.
- [x] Test existing identity backfill, multi-tenant identity reuse and distinct issuer handling in PostgreSQL.
- [x] Complete Local real-Keycloak acceptance, including one principal linked to tenant membership and the PlatformOperator registry.
- [x] Complete real-Keycloak PKCE browser acceptance, six-role Firefox/WebKit accessibility, PostgreSQL logical restore and ephemeral environment cleanup.

**Exit:** M1 complete. The global identity backfill and both API and integrated Local acceptance are merged and green. No role, scope or permission authorization behavior was changed by M1.

### M2 — Multiple scoped role assignments

**Status: Complete for the approved M2 scope.** Additive assignment persistence/backfill, immutable request context, same-assignment permission/scope evaluation, all approved operational and control-plane migrations, independent multiple-role lifecycle APIs, membership administration UI, append-only before/after assignment history, and merged Local real-Keycloak acceptance are complete. InpatientService remains deliberately fail-closed: all IPD permissions remain non-assignable and ungranted until hospital workflow and role policy are approved.

**Increment 1 — storage and compatibility:** [HeapCare.Api PR #162](https://github.com/HeapCare/HeapCare.Api/pull/162), merged as `e91bd75a352a41793ff16b39d38c5da692611097`.

- Adds tenant-owned MembershipRoleAssignment and assignment-owned Tenant/Hospital/Department scopes with restrictive composite relationships and lifecycle/effective-range/actor constraints.
- Backfills exactly one Active assignment per existing membership, copying current role and exact scope rows; legacy columns/routes remain.
- Dual-writes initial-admin provisioning and legacy membership create/update. Role change revokes the prior assignment and creates the new active assignment.
- Membership deactivation remains independent from assignment revocation; inactive membership is still the deny gate.

Exact-head evidence:
- [API CI #46178720205](https://github.com/HeapCare/HeapCare.Api/actions/runs/46178720205): build + EF model-drift guard passed; 12/12 unit and 277/277 integration tests passed.
- [Docker Integration Verification #46178720254](https://github.com/HeapCare/HeapCare.Api/actions/runs/46178720254): passed, including container/volume cleanup.
- [PostgreSQL Migration Rehearsal #46178720245](https://github.com/HeapCare/HeapCare.Api/actions/runs/46178720245): idempotent script, populated upgrade and fresh installation passed.

**Merged:** PR #162 as `e91bd75a352a41793ff16b39d38c5da692611097`. The exact-head API, Docker Integration Verification and PostgreSQL Migration Rehearsal checks listed above passed before merge. Storage/backfill only is complete; no request-time authorization consumer changed.

**Increment 2 — assignment request snapshot:** [HeapCare.Api PR #163](https://github.com/HeapCare/HeapCare.Api/pull/163), branch `feature/m2-assignment-authorization-context`, rebased onto `main` at `b1931b85965dc01296a85e491ef390377c077b39`.

- Loads only Active, currently effective assignments with an active TenantRole and validated permission catalogue grants.
- Keeps assignment ID, role, exact scopes and permissions together in an immutable request-scoped context.
- Populates the context from middleware alongside the current legacy context; no route, claim, endpoint or service has switched authorization.

Exact-head evidence:
- [API CI #46179687341](https://github.com/HeapCare/HeapCare.Api/actions/runs/46179687341): build + EF model-drift guard passed; 16/16 unit and 278/278 PostgreSQL integration tests passed.
- [PostgreSQL Migration Rehearsal #46179687378](https://github.com/HeapCare/HeapCare.Api/actions/runs/46179687378): base build, PR build, idempotent script generation, populated upgrade and fresh installation passed.
- The earlier feature-base validation passed API CI and PostgreSQL migration rehearsal, but Docker did not run because the PR targeted a feature branch.
- After PR #162 merged, #163 was retargeted and rebased onto `main`; exact-head API CI, Docker Integration Verification and PostgreSQL Migration Rehearsal are running on merge commit `b1931b85965dc01296a85e491ef390377c077b39` (migration rehearsal has passed; API and Docker are in progress at this update).

PR #163 merged as `441889771a6fcf479a68b48e7974c64dee6d0023` after exact-head API CI, Docker Integration Verification and PostgreSQL Migration Rehearsal passed.

**Increment 3 — assignment-aware evaluator and list scope projection:** [HeapCare.Api PR #164](https://github.com/HeapCare/HeapCare.Api/pull/164), merged as `1dff943ce82b11be43997208310965176cea26f4`.

- Adds Tenant/Hospital/Department resource checks that require the permission and matching scope on the same assignment, preserving current legacy scope inheritance for the compatibility period.
- Adds `GetAuthorizedScopes(permissionCodes)` for list-query filters. Scopes contribute only from assignments that grant every requested permission; permissions cannot be borrowed across assignments.
- [API CI #46180242306](https://github.com/HeapCare/HeapCare.Api/actions/runs/46180242306): Release restore/build and EF model-drift guard passed; 22/22 unit tests and 278/278 PostgreSQL integration tests passed.
- PR #164 merged as `1dff943ce82b11be43997208310965176cea26f4`. Exact-head API CI passed 22/22 unit and 278/278 PostgreSQL integration tests; Docker Integration Verification also passed.
- The evaluator is now used by the facility hierarchy services in PR #165. Other services remain on the legacy membership context until their focused migrations are merged.

**Increment 4 — Facility hierarchy consumer migration:** [HeapCare.Api PR #165](https://github.com/HeapCare/HeapCare.Api/pull/165), merged as `061d55419f7c74267ae09fa5b3615cb1a6cf5d41`.

- Migrates Hospital, Department, Ward, Room and Bed operations to permission-specific assignment scope checks and query projections.
- Department-scoped assignments remain limited to their exact Department for descendant resources; a parent Hospital identifier does not widen the assignment to sibling Departments.
- PostgreSQL integration coverage proves a permission from one assignment cannot borrow the scope of another.
- Exact-head validation on `3308073e2a4f15ef4fbd1b44bf8e87edf4b7aee5` passed API build/test, Docker Integration Verification and PostgreSQL Migration Rehearsal. The initial undefined test-variable compile failure was corrected before the green exact-head run.

**Increment 5 — Patient, duplicate-review and MRN consumer migration:** [HeapCare.Api PR #166](https://github.com/HeapCare/HeapCare.Api/pull/166), merged as `755e7ba866b434676d2d043970c4405aa40f72d7`.

- Migrates PatientService, PatientIdentifierService and PatientDuplicateDetectionService to permission-specific assignment scopes.
- Hospital-wide patient access remains Tenant/Hospital scoped; Department-only assignments can use only the exact Department patient read endpoints.
- MRN policy read/manage, identifier read/assign and MRN lookup each check their own canonical permission and matching Hospital scope.
- Adds a PostgreSQL regression where the legacy HospitalAdmin membership has two Hospital scopes but role assignments split HospitalAdmin at Hospital A and FacilityViewer at Hospital B. The test verifies no scope borrowing for patient registration/search/detail, duplicate review, MRN policy, MRN assignment, identifier read and MRN lookup.
- Exact-head validation on `74d5277fea0e57f66a6619c7ef4a3fbbc9519b6f` passed Release build/EF model-drift, 23/23 unit tests, 280/280 PostgreSQL integration tests, Docker Integration Verification and PostgreSQL Migration Rehearsal (idempotent script, populated upgrade and fresh install).

**Increment 6 — Staff profile and assignment consumer migration:** [HeapCare.Api PR #167](https://github.com/HeapCare/HeapCare.Api/pull/167), merged as `09ca88440550c5f82e1bb3cbeaa5fb509383efec`.

- Migrates StaffManagementService to permission-specific `staff.read` and `staff.manage` assignment scopes.
- Staff profile and assignment reads return only rows visible through assignments granting `staff.read`; Department filters preserve exact Hospital/Department pairs.
- Profile-wide updates/deactivation require every linked StaffAssignment to be within the caller's `staff.manage` scopes; an administrator at one Hospital cannot mutate a profile also assigned to an inaccessible Hospital.
- Staff profile remains separate from OIDC identity/membership. No account linking, credentialing or clinical privileges are introduced.
- Exact-head validation on `a30c18cd484757b7a18bf1aba3639725ada2d21e` passed Release build, EF model-drift, 23/23 unit tests, 281/281 PostgreSQL integration tests, Docker Integration Verification and PostgreSQL Migration Rehearsal.

**Increment 7 — Appointment scheduling and queue consumer migration:** [HeapCare.Api PR #168](https://github.com/HeapCare/HeapCare.Api/pull/168), merged as `566668bace752d2721cb428738999813947f404f`.

- Migrates AppointmentSchedulingService and AppointmentQueueService to assignment-aware, operation-specific authorization.
- Availability session creation uses `availability.manage`; availability list/slots use `availability.read`.
- Appointment book/cancel/reschedule use `appointment.manage`; appointment list/detail use `appointment.read`.
- Check-in, walk-in creation and queue transitions use `queue.manage`; queue list uses `queue.read`.
- Department-targeted operations must pair the permission with Tenant/Hospital scope covering that Department or the exact Hospital/Department scope. An unfiltered Hospital availability list still requires Tenant or Hospital scope.
- Appointment lifecycle, patient-registration preconditions, concurrency locks, queue token sequencing, idempotence and audit behavior remain unchanged.
- Regression tests deliberately give the legacy HospitalAdmin membership Hospital A and B scopes while splitting assignments: HospitalAdmin at A and FacilityViewer at B. All sensitive scheduling and queue operations at B are denied at the service boundary.
- Exact-head validation on `ecc4ac31db2a1d5de07a3c0bc5a33141693a6f1c` passed Release build, EF model-drift, 23/23 unit tests, 282/282 PostgreSQL integration tests, Docker Integration Verification and PostgreSQL Migration Rehearsal.


**Increment 8 — OPD encounter consumer migration:** [HeapCare.Api PR #169](https://github.com/HeapCare/HeapCare.Api/pull/169), merged as `7e06bf919f926755f97149d79b56e78fc8543e74`.

- Migrates OpdEncounterService to separate `encounter.read`, `encounter.manage`, `encounter.sign` and `encounter.amend` permission checks, paired with the same assignment's Department/Hospital scope.
- Preserves validated issuer/subject actor attribution, signed-note immutability and append-only, attributed amendments.
- A split-Hospital PostgreSQL regression checks allowed Hospital A clinical flow and denies create/read/update/sign/amend/close/cancel at Hospital B when the legacy membership is broader.
- Exact-head validation on `ca26c7ef791dc52664a0cdd7a179e106bb90028d` passed Release build, EF model-drift, 23/23 unit tests, 283/283 PostgreSQL integration tests, Docker verification and PostgreSQL migration rehearsal.

**Increment 9 — Billing consumer migration:** [HeapCare.Api PR #170](https://github.com/HeapCare/HeapCare.Api/pull/170), merged as `3452b60abdaf134730eed4cdbf1a70b8ffda2802`.

- Migrates catalogue create/update, invoice create/read, payment recording/history, receipts and daily reports to canonical billing permissions with same-assignment scope checks.
- Preserves the verified catalogue list mapping to `invoice.read`; no new catalogue-read permission was inferred.
- Retains invoice advisory locking, payment sequence/concurrency, audit transaction and financial lifecycle behavior.
- Exact-head validation on `cd73ebface5098bce70319f3b51a61a84d7b4165` passed Release build/EF model-drift, 23/23 unit, 284/284 PostgreSQL integration, Docker and PostgreSQL migration rehearsal.

**Increment 10 — Audit query and export consumer migration:** [HeapCare.Api PR #171](https://github.com/HeapCare/HeapCare.Api/pull/171), merged as `f0c83506532b8a567b311b17f602ed4ac58b4771`.

- Migrates audit list and CSV export to require `audit.read` and Tenant scope on the same active assignment. Hospital/Department assignments cannot borrow the legacy tenant-wide membership scope.
- Keeps validated TenantId filtering before pagination/export and leaves audit schema, append-only behavior, route policies and CSV format unchanged.
- A PostgreSQL regression proves Hospital-scoped assignments are denied while Tenant-scoped assignment access sees only the current tenant's events.
- Exact-head validation on `d3d57639bfb4a8add9ee2ee6d436f36011367e08` passed Release build/EF model-drift, 23/23 unit, 285/285 PostgreSQL integration, Docker and migration rehearsal. The first fixture attempt correctly tripped the tenant persistence guard; the test now seeds each tenant's audit event through its own validated DbContext.

**IPD compatibility boundary:** `InpatientService` remains intentionally fail-closed under the existing route and permission gates. All six IPD permission definitions remain non-assignable and no system role receives them. Do not add an IPD grant or migrate its service boundary in a way that enables access until issue #200 and the approved admission-to-discharge role/workflow matrix are resolved.

**Control-plane increment 11 — TenantRoleAdministrationService:** [HeapCare.Api PR #172](https://github.com/HeapCare/HeapCare.Api/pull/172), merged as `44cf6d2e44ab117f3353964c3c80b14b5a34dad3`.

- Tenant role-definition reads and mutations require `membership.manage` and Tenant scope on the same assignment.
- The complete delegated permission set must be granted together with `membership.manage` on one Tenant-scoped assignment; role listing applies the same whole-role rule.
- Regression coverage prevents borrowing legacy Tenant scope and composing role grants across separate assignments.
- Exact-head validation passed Release build/model drift, 23/23 unit, 287/287 PostgreSQL integration, Docker and migration rehearsal.

**Control-plane increment 12 — TenantMembershipAdministrationService:** [HeapCare.Api PR #173](https://github.com/HeapCare/HeapCare.Api/pull/173), merged as `01bfd4873e24d62d66c05f1826909b5fbcb5012b`.

- Membership listing, creation, updates, deactivation/reactivation and delegation now derive target permissions/scopes from the same active role assignment.
- The entire target scope must be within the caller's `membership.manage` assignment scope; the entire delegated role permission set must be held together on that same assignment covering the target.
- Preserves self-change protection, last tenant-wide HospitalAdmin safeguards, actor attribution, role-assignment history and compatibility dual-write.
- Exact-head validation after rebasing on #172 passed Release build/model drift, 23/23 unit, 288/288 PostgreSQL integration, Docker and migration rehearsal.

**Lifecycle API completion:** [HeapCare.Api PR #175](https://github.com/HeapCare/HeapCare.Api/pull/175), merged as `73e96da5903919381abfbcaffae4d544f47723cd`, adds separate list/create/scope-update/revoke/expire operations for independent assignments. It preserves compatibility columns while preventing legacy single-role updates from overwriting independent assignments.

**Consumer migration and end-to-end evidence:** [assignment-aware consumer migration plan](assignment-aware-consumer-migration-plan.md) records 13 operational service consumers plus the membership/role control plane and the route permission matrix. Twelve operational consumers are migrated; InpatientService intentionally remains fail-closed behind non-assignable IPD grants. The merged Local full-stack acceptance verifies a real Keycloak principal holding multiple roles in one Tenant, same-assignment scope checks, sibling-department denial, compatibility updates, revocation/expiry, and the merged before/after audit history.

**Remaining policy-gated boundary (not an M2 implementation defect):**

- Keep InpatientService fail-closed until hospital representatives approve the six IPD permissions, role responsibilities, admission/transfer/cancellation/discharge workflow and patient/bed visibility rules. No IPD permission is assignable or granted.
- Continue the non-HTTP reference scan and operation-level parity review as new services are introduced; any newly discovered reader/writer must use the shared same-assignment evaluator before it is exposed.
- Do not add TenantAdmin, FacilitySite scope, production identity-provider settings, patient-sharing semantics or legacy membership-column deletion without the corresponding decision and separate migration.

TenantAdmin remains gated on the approved permission/delegation matrix in [the TenantAdmin decision worksheet](../product/decisions/tenant-admin-permission-and-delegation-decision.md). The current blanket system-role assignment permission can also assign ClinicalUser, so it must not be granted to TenantAdmin until clinical and non-clinical role assignment are separated and tested. No new clinical/IPD permissions, patient-visibility changes, FacilitySite scopes or legacy-column removal are part of these increments.

**Final M2 merge and verification evidence — 2026-11-29:**

- **Independent role-assignment APIs:** [HeapCare.Api PR #175](https://github.com/HeapCare/HeapCare.Api/pull/175), merged as `73e96da5903919381abfbcaffae4d544f47723cd`. Exact-head validation passed Release build, EF model-drift, PostgreSQL integration (289), Docker and PostgreSQL migration rehearsal.
- **Membership assignment UI:** [HeapCare.Web PR #118](https://github.com/HeapCare/HeapCare.Web/pull/118), merged as `efcaf75025e86a2f951d600acee99586d4a081fb`. Exact-head validation passed 156 unit tests, TypeScript/Vite production build, Chromium E2E, Docker smoke and Firefox/WebKit accessibility checks.
- **Real Keycloak multiple-role acceptance:** [HeapCare.Local PR #53](https://github.com/HeapCare/HeapCare.Local/pull/53), merged as `7e2e01aef0dfcc4413ba80b4509748d93cee8cf9`. Full-stack run [#46233171701](https://github.com/HeapCare/HeapCare.Local/actions/runs/46233171701) passed against the merged API/Web `main` branches.
- **Append-only before/after assignment history:** [HeapCare.Api PR #176](https://github.com/HeapCare/HeapCare.Api/pull/176), merged as `f847f0b91d4738251439bada2ebe75e9f372d0d0`. Added tenant-scoped JSONB snapshots, immutable audit persistence and a scope-protected paginated history API. Exact-head Release build, PostgreSQL tests, EF drift, Docker and migration rehearsal passed.
- **Real Keycloak audit-history acceptance:** [HeapCare.Local PR #54](https://github.com/HeapCare/HeapCare.Local/pull/54), merged as `d69c876e3ec8373c8df0a8e67488ee444d52247f`. Full-stack run [#46234842372](https://github.com/HeapCare/HeapCare.Local/actions/runs/46234842372) passed, validating the actual Created → ScopesUpdated → Revoked snapshots, scopes, actor and reasons through the merged API.

**Exit:** M2 implementation and merged acceptance are complete. API PRs #175/#176, Web PR #118 and Local PRs #53/#54 are merged; exact-head API Release build/integration/model-drift/Docker/migration checks and Local real-Keycloak/PostgreSQL/PKCE/accessibility acceptance passed.

### M3 — Identity-provider lifecycle and invitations

**Repositories:** HeapCare.Api; HeapCare.Local; possibly HeapCare.OtpService only after its separate security gates.

- Define provider-neutral identity administration contracts and explicit provider capabilities.
- Implement the local Keycloak adapter first.
- Add tenant-bound, short-lived invitation lifecycle and verified acceptance.
- Add provider account enable/disable, password-recovery delegation and session revocation only where provider support can be verified.
- Keep provider calls outside database transactions; reconcile partial failures with pending states and idempotency.
- Do not store passwords or OTP plaintext, and do not treat email delivery as identity verification.

**Exit:** real-Keycloak tests cover invite, accept, expiry, revoke, deactivation, reactivation and provider-operation failure/retry. Unsupported provider capabilities are reported accurately.

### M4 — Tenant and platform administration UI

**Repositories:** HeapCare.Web; HeapCare.Api; HeapCare.Local.

- Platform onboarding: create Tenant, invite the first TenantAdmin and complete activation.
- Tenant user directory: list memberships, invitation status and active role assignments.
- TenantAdmin workflow: create/manage authorized Hospitals and accepted sites; invite HospitalAdmins and delegated users.
- HospitalAdmin workflow: assign roles only within delegated Hospital/Department scope.
- Display effective access explanations without relying on frontend checks for security.
- Preserve responsive, keyboard and accessible interaction patterns.

**Exit:** end-to-end real-Keycloak browser workflows for PlatformOperator, TenantAdmin and HospitalAdmin pass; forbidden cross-scope operations return server-side denials and auditable outcomes.

### M5 — FacilitySite and branch/clinic scope integration (dependent on ADR-019)

**Repositories:** HeapCare.Api; HeapCare.Web; HeapCare.Local; HeapCare.Doc.

- Use the [Facility Site, Operating Facility and Patient-Access Decision Worksheet](../product/decisions/facility-site-organization-and-access-decision.md) to record the representative pilot hierarchy and resolve the operational CareFacility vs physical FacilitySite boundary.
- Resolve the open clinic, branch, campus, department, patient-registration, MRN, staff, scheduling, billing and reporting decisions in ADR-019 / issue #198.
- Only after acceptance, add FacilitySite as an additive registry and backfill each existing Hospital to one Hospital-type site.
- Introduce explicit site role scopes without implicit parent/child permission inheritance.
- Add site context to modules incrementally while preserving current HospitalId contracts.
- Test tenant isolation and sibling-site denial for patient, staff, appointment, clinical, billing and audit workflows.

**Exit:** representative single-hospital, multi-hospital, campus/branch and standalone-clinic scenarios pass PostgreSQL and Local real-Keycloak acceptance.

### M6 — Integrated security and migration acceptance

**Repositories:** HeapCare.Api; HeapCare.Web; HeapCare.Local; HeapCare.Doc.

- Fresh database install and populated database upgrade.
- Migration-script reapplication and EF snapshot/model-drift checks.
- PostgreSQL concurrency, uniqueness, admin-lockout and rollback tests.
- Current API contract compatibility and Web role-assignment journeys.
- Real-Keycloak multi-tenant, multiple-role and identity-lifecycle workflows.
- Audit success, denial, before/after and failure-rollback coverage.
- Review threat model, MFA expectations, access review and applicable privacy/legal requirements.
- Retire legacy role/scope columns only in a separate release after all consumers are migrated and rollback is proven.

**Exit:** all acceptance criteria in ADR-020 are evidenced; no open critical/high authorization or migration defect remains.

## Low-priority future capability — platform tenant portfolio overview

**Priority:** Low; deliberately excluded from M0–M6 critical path.

A designated HeapCare owner/operator may later need an informational, read-only view of customer Tenants and their Hospitals/sites.

- Add a separately assigned platform permission such as platform.tenant-portfolio.read.
- Do not hardcode the owner's email, OIDC subject or account identifier in code.
- Show only approved organization metadata: tenant name/slug/status and hospital/site name/type/status, optionally aggregate counts.
- Exclude patient and clinical data, staff personal data, membership subject identifiers, credentials and operational write actions.
- Do not create tenant membership or impersonation access.
- Enforce read-only API authorization and audit each query.
- Design the API projection so this can be delivered later without coupling it to TenantMembership or clinical authorization.

## Existing cross-workstream backlog

| Item | Repository / issue | Next step |
|---|---|---|
| FacilitySite / branch / clinic hierarchy | HeapCare.Doc #198 | Keep open; resolve operational decisions before schema implementation |
| IPD ADT and bed-management | HeapCare.Doc #200 | Continue approved ADT policy, cancellation/discharge and Web gates separately |
| Manual accessibility acceptance | HeapCare.Doc #201 | Complete native OS/screen-reader acceptance after affected UI changes |
| Production identity and infrastructure | HeapCare.Doc #197 | Deferred until local product backlog and production-readiness review |
| OTP security | HeapCare.Mobile #2 / #3 and HeapCare.OtpService | Blocked/deferred; do not depend on OTP for the identity redesign |

## Repository responsibilities

| Repository | Responsibility |
|---|---|
| HeapCare.Api | Identity, membership, role-assignment, invitation contracts/services, persistence, authorization and audit |
| HeapCare.Web | Platform onboarding, organization user directory, invitations and multiple scoped role assignments |
| HeapCare.Local | Keycloak/PostgreSQL integrated acceptance, migration and browser workflows |
| HeapCare.Doc | ADRs, data model, migration plan, permission matrix and decision register |
| HeapCare.OtpService | Not part of initial identity lifecycle unless separately approved after its security gates |

## Delivery rules

- Work in short-lived branches and focused PRs; do not commit directly to main.
- Do not merge without exact-head CI, PostgreSQL integration, migration rehearsal and required Local acceptance.
- Do not change existing role grants or enable new clinical permissions as a side effect of the membership redesign.
- Do not delete or rename legacy columns in the initial migrations.
- Any unexpected privilege expansion, tenant isolation regression or audit inconsistency blocks merge.
- Keep all work local-first; deployment planning remains deferred under issue #197.

## Progress reporting

Update this plan and HeapCare.Doc roadmap when each milestone changes state. Report implemented code, merged PRs, exact CI/Local evidence, remaining blockers and any decisions requiring hospital/product input. A passing build alone is not milestone completion.

## Implementation status update — 2026-11-29 (M2/M3 delivery)

### Verified complete

- **M2 independent role assignment lifecycle:** API persistence, assignment-aware authorization snapshots, same-assignment permission/scope evaluation, operational service migration, control-plane delegation, and independent list/create/scope-update/revoke/expire APIs are merged. Legacy membership Role/Scopes remain compatibility adapters; new assignment history is append-only.
- **M3 invitation API and persistence:** HeapCare.Api PR #178 is merged. The EF migration `20261129173901_AddTenantInvitations` was generated from the live model. API Release build, EF model-drift check, PostgreSQL integration/unit suite (291 tests), Docker Integration Verification, and fresh/populated PostgreSQL migration rehearsal passed.
- **M3 real identity acceptance:** HeapCare.Local PR #56 is merged. Full nine-service Compose acceptance passed against HeapCare.Api `main`, including real Keycloak-issued identities, verified-email matching, single-use redemption, multiple independently scoped role assignments, same-assignment scope isolation, Chromium PKCE browser acceptance, Firefox/WebKit accessibility baseline, and PostgreSQL backup/restore.
- **M3 Web administration experience:** HeapCare.Web PR #119 is merged as `c8be2269cc152a57439df3fa8f5572b79954cc83`. It adds invitation creation/list/resend/revoke/expire in the tenant membership workspace, including independent per-role scopes and explicit “delivery not configured” messaging. The merged invitation panel is now the primary Web-side M3 invitation surface.

### Security and delivery boundaries retained

- Invitation routing email is not an identity key. Acceptance binds to the validated OIDC issuer + subject and exactly one verified email claim that matches the invitation.
- The invitation secret is 256-bit high entropy, stored only as a SHA-256 hash, one-time, and rotated on resend. Secret disclosure is opt-in and Development-only; it is disabled by default.
- No email is sent today: the API reports delivery as `NotConfigured` unless the local Development hand-off is explicitly enabled. SMTP/email provider integration is still open.
- Invitation lifecycle history and membership role-assignment history are append-only; invitation acceptance and requested role assignment creation commit in the same audited transaction.
- IPD permission definitions remain non-assignable and ungranted. No patient visibility expansion, TenantAdmin grant, FacilitySite schema change, production provider configuration, or deployment change is included.

### Remaining M3/M4 work

1. Configure and security-review a production invitation delivery provider (templates, retry/outbox, bounce/invalid-address handling, privacy-safe telemetry and rate limits).
2. Complete provider account lifecycle operations that are still outside the current local provider-administration adapter, including approved recovery/session-revocation workflows and failure/retry behavior.
3. Verify the merged Web invitation panel (PR #119) against the merged API contract and continue its end-to-end Local acceptance.
4. Add invitation access-review/reporting UX and administrative audit-history views.
5. Continue the M4 platform onboarding and tenant user-directory experience; do not equate tenant, hospital, branch or clinic records. Web PR #122 is the active invitation-first usability refinement.

**Exit:** M3 is partially delivered, not fully closed, until delivery-provider operations and the outstanding provider identity lifecycle/recovery controls are implemented or explicitly deferred by product/security owners. M4 remains in progress after the Web invitation panel is merged; continue the invitation-first people workspace and real-Keycloak acceptance.


## Implementation status update — 2026-11-30 (PR reconciliation and M3/M4 follow-through)

### Verified complete and merged

- **M1/M2 API implementation ticket:** HeapCare.Api #159 is closed as complete. Global issuer/subject identity, assignment-owned scopes, same-assignment permission/scope enforcement across the approved operational/control-plane consumers, additive compatibility migration, independent assignment lifecycle and append-only before/after audit are merged. The M1/M2 Local acceptance remains recorded above. Closing #159 does not close the parent redesign epic or approve the deferred TenantAdmin, FacilitySite, IPD or legacy-column-retirement decisions.
- **Role-assignment audit experience:** HeapCare.Web PR #120 is merged as `56dbc5e7971ebf873a60ecb979c4901f761d5a49`. The workspace exposes append-only before/after history with actor, reason and scope details, plus previous/next pagination. Exact-head Web CI run #46332633131 passed unit/build, Chromium browser E2E, Docker/CSP smoke and Firefox/WebKit accessibility smoke.
- **Public doctor journey:** HeapCare.Doc PR #246 is merged as `ea66b97bcb572ad90dcaedcb776b4238e11d1e63`. The blueprint, proposed ADR-021, detailed doctor workflow and standalone HTML addendum now live on `main`. This is a proposed and gated workflow; it does not enable doctor privileges or prescribing.
- **Public clinical and hospital user journeys:** HeapCare.Site PR #16 is merged as `a6b4e4493faee3026ae6e2469fccff4fedbc9b4f`; PR #17 is merged as `b744fa059b1f5a789fe6b0b0ca6d6eac0f815f18`. The public site now shows the doctor journey and role-based organization, reception, patient/guardian, nursing, pharmacy, diagnostics, IPD, billing and follow-up journeys. Pages distinguish current foundations from planned or gated capabilities. Site CI #46332840203 passed build, container startup and public-route smoke tests.

### M3 identity lifecycle — implementation and acceptance

- **Invitation backend:** HeapCare.Api PR #178 is merged as `6b234ddb0cda5e1d14fbb761076c15c7ea79b257`; tenant-bound single-use invitations, verified issuer/subject acceptance, independent requested role assignments, audited lifecycle and PostgreSQL migration are implemented.
- **Invitation administration UI:** HeapCare.Web PR #119 is merged as `c8be2269cc152a57439df3fa8f5572b79954cc83`. Create/list/resend/revoke/expire and one-time Development hand-off are exposed. Delivery status remains explicitly `NotConfigured` when an email provider is absent.
- **Provider lifecycle boundary:** the local Keycloak adapter and real-Keycloak verifier cover status lookup, disable/enable, provider-confirmed session logout, accurate access-token caveat, and an explicit `Unsupported` password-recovery response while local SMTP/action-email delivery is not configured. Tenant administrators remain denied the PlatformOperator-only provider administration routes.
- **Provider disablement vs tenant membership regression:** HeapCare.Local PR #58 is merged as `b25fa87e5720eeb7ab44042a45e4b2da5532b9b8`. It creates an active Tenant membership, disables the external Keycloak identity, proves that membership and its independently scoped role assignment remain active, re-enables the same issuer/subject, and verifies the existing tenant context is restored. Exact-head Local run [#46335365348](https://github.com/HeapCare/HeapCare.Local/actions/runs/46335365348) passed both jobs: local tooling/Keycloak/Compose/observability validation and the complete nine-service real-Keycloak/PostgreSQL flow, including the provider lifecycle assertions, Chromium PKCE, six-role Firefox/WebKit accessibility baseline, PostgreSQL logical backup/restore and isolated cleanup.
- **Remaining M3 decisions:** do not claim email delivery or password recovery is live. Any production delivery provider, templates, retry/outbox, bounce handling, rate limits and provider recovery must go through a separate security/privacy/product review. M3 remains partially complete until the delivery/recovery scope is implemented through an approved channel or explicitly deferred by owners.

### M4 tenant people and access experience

- **Invitation-first workspace:** HeapCare.Web PR #122 is merged as `c8cb9da86dbdf69d750f2fb718783e9c03d1e976`. The invitation flow is the primary path, direct issuer/subject linking is a collapsed advanced section, authenticated external identity is explicit, and compatibility-role terminology is removed from the main membership card. The API remains the authorization authority. Exact-head Web CI run [#46335815149](https://github.com/HeapCare/HeapCare.Web/actions/runs/46335815149) passed the unit suite, production build, Chromium browser E2E, OIDC suite discovery, Docker/CSP smoke, and Firefox/WebKit accessibility smoke.
- **Real-Keycloak invitation browser journey:** Web PR #123 (`b518321c0afc5dfa841b4f7d4f4252c2d1b07cfa`) adds Chromium create/resend/revoke coverage using an authenticated HospitalAdmin and a synthetic address. Web PR #124 (`2c295c6dadcf96bac122ff212a061e4fa1cbccd7`) makes the Development hand-off/no-email state explicit. Web PR #125 (`aff6d5a996cd19f7369b6bae675624dd65445161`) fixes the exact heading selector discovered by the first Local browser run. Their exact-head Web CI runs #46337472470, #46337990168 and #46338380947 passed.
- **Department selection usability:** Web PR #126 is merged as `ac90298c559c63e95b38c5cd8dda9265d5f48b65`. The last Department is remembered per authenticated OIDC issuer/subject, Tenant and Hospital in tab-scoped session storage, validated against the current API-filtered Department list, and shared across appointments, queue, billing and clinical workspaces. Exact-head Web CI run #46338934569 passed unit/build, Chromium E2E, OIDC suite discovery, Docker/CSP and Firefox/WebKit accessibility smoke.
- **Guided team onboarding:** HeapCare.Web PR #144 is merged as `b9bb44338e140d4c5605df0b428ff5b818bc4660`; exact-head Web CI run [#46391902181](https://github.com/HeapCare/HeapCare.Web/actions/runs/46391902181) passed unit tests, production build, Chromium E2E, Docker/CSP smoke and Firefox/WebKit accessibility smoke. People & Access now guides administrators through invitation, membership/role-scope review and optional workforce-profile creation, with links to the existing screens. This is guidance/navigation only: it does not send email in the current environment, provision OIDC identities, link staff profiles to login identities, or grant provider/clinical privileges.
- **Paired Local M4 acceptance:** HeapCare.Local PR #59 is merged as `d257ed515fbed13a4c335676ddf3c369be0ae1e6`. Exact-head full-stack run [#46340171532](https://github.com/HeapCare/HeapCare.Local/actions/runs/46340171532) passed tooling and all nine-service acceptance stages using Web `main` `1f0939486a93964a19ec5c3c9379d9289ac8c97e`. Real-Keycloak invitation create/accept/resend/revoke, one-time secret rotation, persisted-list secret withholding, same-assignment authorization and denied patient/clinical/IPD access passed. PostgreSQL logical backup/restore verified 39 application tables with matching row counts. The Web Chromium PKCE invitation create/resend/revoke journey, six-role Firefox/WebKit authenticated accessibility baseline and isolated stack cleanup passed. This accepts the local Development invitation lifecycle; it does not provide outbound email, password recovery, production PITR or production identity delivery.
- **Integrated six-role keyboard and People & Access acceptance:** HeapCare.Local PR #60 is merged as `a5c6b8081087079fafc0f9d4b5aee9d363cad3cf`. The final exact-head Local run [#46388513271](https://github.com/HeapCare/HeapCare.Local/actions/runs/46388513271) passed both jobs against API `6b234ddb0cda5e1d14fbb761076c15c7ea79b257`, Web `00b99e40aeba080438e35f40d5dcc2bb4a124d2c`, Local merge ref `aee414548a77d0ac3d817cf91a923c4b3af0a8d7` (PR #60 head `68a71ce158c129c309efd59235e9817ed5a7fed4`) and Observability `84bc2ec84de9a1378ac376491d6f6e38dfdcabb6`. Nine-service Compose, real-Keycloak tenant/role/scope checks, PostgreSQL logical restore (39 tables with matching row counts), Chromium PKCE (**15 passed**), Firefox and WebKit six-role baselines (**6 passed, 1 intentionally skipped each**) and isolated cleanup passed. The Browser role-assignment journey created and rendered a Department-scoped FacilityManager assignment through the parent membership refresh, revoked only the new assignment, and preserved the seeded FacilityViewer assignment. Web PR #146 (`00b99e40aeba080438e35f40d5dcc2bb4a124d2c`) fixed the parent-list unmount that had hidden the newly created row; Local #60 provides the integrated acceptance.
- **Still gated:** the first TenantAdmin journey requires approval of the [TenantAdmin permission/delegation worksheet](../product/decisions/tenant-admin-permission-and-delegation-decision.md). Current platform onboarding provisions an already-existing OIDC identity as HospitalAdmin; it does not create provider identities or send an invitation. Do not add TenantAdmin or broader clinical access merely to complete the UI.
- **Profile enrichment:** issuer + subject remain the external identity reference. Verified staff/provider profile linking and display-name enrichment are separate work and must not be inferred from email.
- **M4 governance still required:** first TenantAdmin invitation/activation and any TenantAdmin role/delegation grants remain blocked pending approval of the [TenantAdmin permission/delegation worksheet](../product/decisions/tenant-admin-permission-and-delegation-decision.md) and API #180. Do not add TenantAdmin or broader clinical access merely to complete onboarding.
- **Usability acceptance still required:** conduct moderated workflow review with front-desk, billing and clinical users. Automated browser/keyboard regressions do not prove unaided task completion, native assistive-technology support or WCAG 2.2 AA conformance; manual testing remains open under Doc #201.

### Current cross-workstream boundaries

- TenantAdmin permission/delegation policy is not yet approved.
- FacilitySite/branch/clinic scope remains dependent on HeapCare.Doc #198 / ADR-019 decisions; no new schema or inheritance was introduced.
- IPD cancellation/discharge policy, role grants and integrated Web/Local acceptance remain governed by HeapCare.Doc #200; all IPD permissions stay non-assignable and ungranted.
- Manual OS and assistive-technology accessibility acceptance remains open under HeapCare.Doc #201; automated browser smoke is not a WCAG conformance claim.
- Production identity/deployment remains deferred under HeapCare.Doc #197.
- The low-priority read-only platform tenant portfolio view remains post-core-redesign, with no hardcoded owner identity or tenant impersonation.

**Checkpoint rule:** PRs #58, #59 and #122–#127 are merged after their exact-head Local/Web workflows passed. The local Development invitation lifecycle is accepted; M3/M4 remain open for outbound delivery/recovery, TenantAdmin approval and integrated onboarding governance. Do not close a milestone based on a build alone.
