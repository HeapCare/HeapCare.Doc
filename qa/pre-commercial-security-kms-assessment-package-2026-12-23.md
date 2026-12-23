# HeapCare Pre-Commercial Security, Threat Model & KMS Key-Custody Package

**Date:** 2026-12-23  
**Status:** Internal technical preparation complete; **Independent penetration test and production KMS/HSM custody remain PENDING external execution.**

## 1. Threat Model & Attack-Surface Inventory
- **Control Plane (`HeapCare.Api` + `Keycloak`):** Authorization Code + PKCE, validated `iss`/`sub` claims, `TenantScopedEndpointMetadata` middleware enforcement, fail-closed RBAC (`AuthorizationPolicies`), and non-self-approvable governance/privilege/recovery workflows.
- **Data Store (`PostgreSQL`):** `TenantOwnedEntity` enforcement in `HeapCareDbContext.SaveChangesAsync`, immutable signed clinical records & append-only corrections, and non-deletable procurement/audit ledgers.
- **Web Client (`HeapCare.Web`):** CSP/security headers, zero PHI in browser storage, `DEMO — NOT A TAX INVOICE` non-statutory watermark, and `409 Conflict` server-side gates for `M22`, `M23`, `M38`, and `M39`.
- **OTP Service (`HeapCare.OtpService`):** CSPRNG generation, keyed HMAC verification, fixed-time comparison, atomic one-time consumption, rate limits, lockout, and `SecurityHoldActive` delivery block.

## 2. Internal Assurance & Scan Evidence (Not an Independent Pen-Test)
- **API Unit & PostgreSQL Integration Tests:** `HeapCare.UnitTests` (`42/42` passed) and `PreCommercialGovernanceApiTests` (`1/1` passed against PostgreSQL 16 in `HeapCare.Api #248`).
- **Web Tests & Contrast Checks:** `65/65` test files (`618/618` tests), contrast verification (`12/12` overview + `5/5` patient workspace tabs), and `tsc -b && vite build` (`HeapCare.Web #365`).
- **OTP Security Tests:** `HeapCare.OtpService.Tests` (`5/5` passed).
- **Static Analysis:** CodeQL workflows enabled on `HeapCare.Api` and `HeapCare.Web`.

## 3. Secret-Handling & Vulnerability Remediation Register
| ID | Area | Finding / Control | Status |
|---|---|---|---|
| SEC-01 | SMTP Credentials (`M24`) | Prior SMTP credential revocation unconfirmed | **Security Hold Active** — delivery blocked; zero secrets in repo |
| SEC-02 | Dependency Updates | Open Dependabot PRs in Api/Web/Local/Observability | Tracked via GitHub Dependabot; evaluated per release |
| SEC-03 | PHI Redaction (`M36`) | OTel/Serilog/Kibana redaction enforced | **Technically Verified** |

## 4. Independent Penetration Test Scope & Rules of Engagement (Pending)
- **In Scope:** `HeapCare.Api`, `HeapCare.Web`, `Keycloak` OIDC/PKCE flows, `HeapCare.OtpService`, tenant/hospital isolation, privilege escalation (`#200`, `#245`), and `M22`/`M23`/`M38`/`M39` gate bypass attempts.
- **Out of Scope:** Real patient PHI (synthetic data only), live SMTP/SMS gateways.
- **External Gate:** Signed independent assessor report and accepted remediation evidence.

## 5. Provider-Neutral KMS & Key-Custody Design (`M31` / `M37`)
- **Abstraction:** `IKeyManagementService` (`HeapCare.Api #248`) with `LocalDevKeyManagementService` (`IsLocalDevelopmentOnly = true`) for synthetic dev data only.
- **Envelope Encryption:** Separate Data Encryption Keys (DEKs) from Key Encryption Keys (KEKs); master keys never stored with database backups or source control.
- **Two-Person Custody:** `Recovery`, `Revocation`, and `MasterKeyRotation` events require a distinct `SecondApproverSubject` (`409 kms.two_person_required` / `kms.self_approval_forbidden`).
- **External Gate:** Future legal-entity cloud tenancy, named key custodians, HSM/managed KMS provisioning, and verified recovery ceremony.
