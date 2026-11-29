# Tenant Invitations and Provider Identity Lifecycle — Implementation Plan

**Status:** Proposed M3 implementation contract; local-first, pending security/product review.  
**Related:** [ADR-020 — User Identity, Tenant Membership and Scoped Role Assignments](../architecture/decisions/ADR-020-user-identity-membership-and-scoped-role-assignments.md), [User-management redesign execution plan](user-management-redesign-plan.md), HeapCare.Api #160, HeapCare.Web #110, HeapCare.Local #51.

## 1. Goals and non-goals

M3 makes it possible to invite a person into a customer Tenant with one or more independently scoped roles, accept the invitation through an authenticated OIDC identity, and manage provider-level identity status without confusing provider accounts with HeapCare membership.

The work remains local-first. The first implementation adapter targets the existing local Keycloak realm. Do not configure a production identity provider, SMTP service, custom domain, paid email service or production credentials.

The following are deliberately separate lifecycle dimensions:

- **Provider identity:** whether the identity provider allows a user to authenticate.
- **Tenant membership:** whether the issuer/subject belongs to one customer Tenant.
- **Role assignment:** which role and organization scopes are granted within that membership.
- **Invitation:** whether a single-use invitation can still be redeemed.

Disabling one dimension must not silently mutate another. In particular, provider disablement must not delete memberships, revocation of one role assignment must not deactivate the membership, and invitation expiry must not change an existing membership.

## 2. Trusted identity and acceptance invariant

The external identity key remains the validated OIDC **issuer + subject** pair. Email is only an invitation-routing attribute.

An invitation may be accepted only when all of the following hold:

1. The request has a signature-, issuer-, audience- and lifetime-validated OIDC access token.
2. The application derives the issuer from the validated security token, not a request body or untrusted claim.
3. The token contains exactly one non-empty subject.
4. The caller supplies the invitation's one-time random secret; the server hashes it and locates the matching invitation.
5. The invitation is still Pending, is not past its expiry, and has not already been redeemed or revoked.
6. The authenticated token has a verified email claim, and its normalized address matches the invitation's routing address. This is an additional mismatch check; it is never used as the identity key.
7. The membership is bound to the validated issuer + subject. No lookup or merge by email is allowed.

The one-time invitation secret is the proof that the recipient received the invitation. The verified OIDC principal establishes which external account is accepting it.

An invitation secret must be generated with a cryptographically secure random generator, contain at least 256 bits of entropy, be shown or delivered only once, be stored only as a one-way hash, and never appear in logs, telemetry, audit payloads or exception messages. A retry must never make an accepted secret reusable.

## 3. Invitation persistence model

Use normalized tenant-owned tables; do not store requested roles/scopes as an unvalidated JSON blob.

### TenantInvitation

Recommended fields:

- `Id`, `TenantId`, normalized `InvitedEmail`, `SecretHash`.
- `Status`: Pending, Accepted, Expired or Revoked.
- `ExpiresAtUtc`, `CreatedAtUtc`, `UpdatedAtUtc`, `Version`.
- `CreatedByIssuer`, `CreatedBySubject`, `Reason`, optional client `IdempotencyKey`.
- `AcceptedByIssuer`, `AcceptedBySubject`, `AcceptedAtUtc`.
- `RevokedByIssuer`, `RevokedBySubject`, `RevokedAtUtc`.
- Optional replacement/supersession reference and provider invitation reference, if a future provider supports a managed invitation flow.

The database must enforce Tenant isolation and unique secret hashes. `IdempotencyKey` is unique within the Tenant when supplied. Never persist the plaintext invitation secret.

### TenantInvitationRoleAssignment

One requested role per row, linked to the TenantInvitation and a TenantRole using composite TenantId keys. Store `EffectiveFromUtc`, optional `EffectiveUntilUtc`, and reason.

### TenantInvitationRoleAssignmentScope

One validated Tenant/Hospital/Department scope per requested role assignment. Preserve the existing scope rules: Tenant is exclusive; Hospital requires the Hospital ID; Department requires its parent Hospital and Department IDs. FacilitySite is not part of M3 until ADR-019 is accepted.

The role and scopes must be validated at invitation creation and revalidated at acceptance. If the role has been deactivated, its grants have become gated, the Tenant is no longer active, or the requested scopes are no longer valid, acceptance fails without partially creating a membership.

## 4. Invitation lifecycle and transactional rules

| Operation | Allowed transition | Required behavior |
|---|---|---|
| Create | — → Pending | Validate delegated role grants/scopes; persist only the secret hash; return a one-time local hand-off secret only in Development when explicitly enabled |
| Accept | Pending → Accepted | Authenticate OIDC identity, verify one-time secret and verified email, lock invitation, create or extend membership, create role assignments, record accepting issuer/subject |
| Resend | Pending/Expired → Pending | Rotate the secret hash, set a new expiry, invalidate the previous secret; Accepted/Revoked cannot be resent |
| Revoke | Pending → Revoked | Require reason and actor; keep invitation and requested role rows for audit |
| Expire | Pending → Expired | Enforce expiry using UTC; keep the record for audit |

Acceptance must be single-use under concurrency. Lock the invitation row inside the existing audited PostgreSQL transaction (`SELECT ... FOR UPDATE` or an equivalent concurrency-safe update). The operation must create or extend the membership, all requested role assignments, the invitation acceptance state, assignment before/after history and request audit atomically.

If a matching issuer + subject membership already exists and is Active, acceptance may append requested roles that do not already have an active assignment. If the membership is Deactivated, return a conflict and require an administrator to reactivate it through the normal audited membership workflow; acceptance must not implicitly reactivate it. Duplicate active role assignments are rejected rather than silently merging their scopes.

On a retry after a successful acceptance, return a stable conflict/accepted outcome without creating duplicate memberships or assignments. Do not reapply the grants.

External provider calls and invitation delivery calls must never occur inside the database transaction. Use an idempotent orchestration step and persist the provider operation outcome separately. A provider timeout or partial failure must be represented as Pending/NeedsReconciliation, not falsely reported as complete.

## 5. Provider-neutral administration contract

Define the application-facing provider interface independently of Keycloak types. The contract should expose:

- `GetCapabilitiesAsync`
- `GetIdentityStatusAsync(issuer, subject)`
- `SetIdentityEnabledAsync(issuer, subject, enabled)`
- `InitiatePasswordRecoveryAsync(issuer, subject)`
- `RevokeSessionsAsync(issuer, subject)`
- Optional provider-managed invitation/provisioning operations when a provider explicitly supports them.

Every operation returns a typed outcome such as Succeeded, AlreadyInDesiredState, NotFound, Unsupported, Pending or Failed, plus a safe provider correlation identifier when available. Responses must not include access tokens, refresh tokens, client secrets, user passwords or invitation secrets.

Provider capabilities are explicit data, not assumptions. The API must distinguish “unsupported” from “failed”. Do not claim a session has been revoked unless the provider confirms success.

Provider-level actions are global to the external identity and must be protected by the separately authorized platform identity-administration boundary. A Tenant administrator may manage that Tenant's memberships and role assignments, but must not disable the same external identity in every other Tenant.

## 6. Local Keycloak adapter behavior

The first adapter targets the existing local Keycloak deployment and must be tested against a real Keycloak-issued OIDC token.

- Resolve an account only by a validated issuer and provider subject. Do not select an account by email.
- Read status from the provider's actual enabled/disabled field.
- Enable/disable is a provider account operation only; it does not change HeapCare memberships.
- Session logout is successful only when the Keycloak admin endpoint confirms success.
- Password recovery is reported Unsupported while local SMTP/action-email delivery is not configured. Do not implement a password store or local password reset.
- Provider-managed email invitation is Unsupported until a delivery channel is configured. HeapCare's local development invitation hand-off is a separate capability.
- Admin API credentials are local-only configuration, held outside source control and never logged. Validate the authority/realm relationship at startup. Do not include production credentials or change production identity settings.

Keycloak logout invalidates provider sessions/refresh-token sessions. Existing self-contained API access tokens may remain accepted until their expiry unless an online introspection or token-denylist strategy is separately implemented. The API response and documentation must make this limitation explicit; do not label provider logout as immediate bearer-token revocation.

## 7. Local delivery boundary

No SMTP service is included in the current local stack. For development acceptance only, the invitation API may return the generated secret once when both conditions hold:

- ASP.NET Core environment is Development.
- An explicit `IdentityProvider:ExposeLocalInvitationSecret` flag is enabled.

The stored database value is always a hash. The production environment must reject this flag at startup. In other environments, the API returns only an invitation identifier and a delivery status such as Unsupported/NotConfigured; it must not emit the secret or imply an email was sent.

A future `IInvitationDelivery` adapter can send the link through an approved provider. That work remains separate from persistence and acceptance.

## 8. Proposed API surface

Tenant-scoped invitation administration (requires `membership.manage` and delegated assignment scopes):

- `POST /api/v1/tenant/invitations`
- `GET /api/v1/tenant/invitations?page=1&pageSize=50`
- `POST /api/v1/tenant/invitations/{invitationId}/resend`
- `POST /api/v1/tenant/invitations/{invitationId}/revoke`

Authenticated user-scoped acceptance (no existing Tenant membership/header required):

- `POST /api/v1/invitations/accept`

PlatformOperator-scoped provider operations (not available to Tenant administrators):

- `GET /api/v1/platform/identity-provider/capabilities`
- `GET /api/v1/platform/identity-provider/identities/status`
- `POST /api/v1/platform/identity-provider/identities/enable`
- `POST /api/v1/platform/identity-provider/identities/disable`
- `POST /api/v1/platform/identity-provider/identities/password-recovery`
- `POST /api/v1/platform/identity-provider/identities/revoke-sessions`

All endpoints must have named routes, typed request/response contracts, explicit authorization metadata, rate limits for token redemption, and metadata-only audit events. Request/response bodies, secrets, tokens, email content and patient data must not be written to logs or audit payloads.

## 9. Acceptance tests

PostgreSQL + real local Keycloak coverage must prove:

- Tenant-bound invitation creation persists only a secret hash and exact requested role/scope rows.
- The local secret is disclosed only in Development with the explicit flag; production startup rejects it.
- Wrong email, unverified email, invalid/expired/revoked/rotated secret, wrong issuer, and missing/invalid OIDC subject all fail closed.
- Two concurrent acceptance attempts yield at most one membership/assignment creation.
- Accepted invitation is single-use; retry does not create duplicates.
- An existing Active membership receives only requested non-duplicate assignments; a Deactivated membership is not implicitly reactivated.
- Role deactivation, permission-gate changes, Tenant suspension and invalid scopes between invite and acceptance block the grant.
- Resend rotates the secret and the old secret immediately stops working.
- Revoked and expired invitations remain in the audit/history trail.
- Provider account disable/enable does not mutate tenant memberships.
- Password recovery and provider invitation delivery return Unsupported when SMTP is unavailable.
- Session revocation is reported as successful only on provider confirmation, and documentation states that existing JWT access tokens can remain valid until expiry.
- Provider outages/timeouts leave a retryable, reconcilable outcome without partial database writes.
- No password, provider token, client secret, invitation secret or clinical data is stored or logged.

## 10. Deferred boundaries

Remain out of scope for M3 local implementation: production IdP selection/configuration, SMTP or paid email, production domains/hosting, MFA policy rollout, multiple issuer linking, immediate JWT token revocation, OTP service integration, FacilitySite scope, TenantAdmin role/grants and clinical/IPD permission activation.
