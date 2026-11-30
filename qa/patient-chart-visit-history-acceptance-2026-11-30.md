# Patient Chart — first visit-history timeline acceptance

**Assessment date:** 2026-11-30  
**Status:** First read-only OPD visit-history slice implemented and integrated in the local stack. This is not a complete longitudinal Patient Chart, a clinical-policy approval, a hospital-pilot sign-off or a production-readiness claim.

## Delivered slice

The first Patient Chart increment adds a bounded, summary-only OPD encounter-history timeline for a patient already known in the currently selected Hospital and opened through an authorized clinical encounter.

### API

Merged in [HeapCare.Api PR #183](https://github.com/HeapCare/HeapCare.Api/pull/183), merge commit `b436f48ebaf69efd5abc4f167f8588916e956bb7`.

Endpoint:

`GET /api/v1/hospitals/{hospitalId}/opd/patients/{patientId}/clinical-history`

Supported query parameters:
- `departmentId` — optional department filter.
- `page` — bounded page number.
- `pageSize` — defaults to 25 and is capped at 100.

The response is deliberately limited to encounter ID, department ID/name, encounter status, started/signed/closed timestamps and an amendment-presence flag. Results are ordered newest first with encounter ID as a stable tie-breaker.

Authorization is enforced server-side. The caller must hold both `patient.identity.read` and `encounter.read` on the **same active role assignment**, with the resource inside that assignment's Hospital/Department scope. Department-scoped access additionally requires an existing queue relationship in that same Department. Hospital registration alone does not disclose a patient's history across Departments.

### Web

Merged in [HeapCare.Web PR #151](https://github.com/HeapCare/HeapCare.Web/pull/151), merge commit `ae06028b71944f18f1ffd4e89ed75fd7248c940f`.

The Clinical workspace:
- Shows the summary timeline only after the clinician explicitly confirms the identity of the patient in the currently opened encounter.
- Makes no clinical-history request before that confirmation.
- Displays visit timestamp, authorized Department name, encounter status, signature/closure timestamps and whether an amendment exists.
- Uses bounded 25-item paging with an explicit “Load older visits” action.
- Clears history when identity confirmation or encounter context is removed.
- Discards stale asynchronous responses when the patient or encounter context changes.

The Web PR's exact-head checks passed 197 unit tests, 25 Chromium E2E tests and six Firefox / six WebKit accessibility smoke tests.

## Full-stack acceptance evidence

Merged in [HeapCare.Local PR #63](https://github.com/HeapCare/HeapCare.Local/pull/63), merge commit `1bd2043521bfc616ed6e3435ebaf8f860414e656`.

Exact full-stack run: [Local Actions run #46414453533](https://github.com/HeapCare/HeapCare.Local/actions/runs/46414453533).

Both required jobs passed:
- Local tooling validation.
- Full nine-service Docker stack and API telemetry verification.

The workflow recorded these exact cross-repository revisions:
- API: `b436f48ebaf69efd5abc4f167f8588916e956bb7`.
- Web: `ae06028b71944f18f1ffd4e89ed75fd7248c940f`.
- Observability: `84bc2ec84de9a1378ac376491d6f6e38dfdcabb6`.
- Local PR head under test: `669cbecde10d7d4065f93e0b357dd7847d43cbb3`.

Observed results:
- Complete nine-service Compose stack started and passed its smoke checks.
- Real Keycloak issuer/discovery and issued-token issuer/audience checks passed.
- Persisted tenant membership and assignment-scope checks passed.
- Real-Keycloak Authorization Code + PKCE Chromium browser acceptance: **15 passed**.
- Authenticated six-role Firefox baseline: **6 passed**.
- Authenticated six-role WebKit baseline: **6 passed**.
- PostgreSQL logical backup and isolated restore completed for **39 application tables**, with matching row counts.
- API-to-Collector-to-Jaeger traces, an Npgsql database span and Collector-fed API request metrics were verified.
- All nine containers, CI volumes, network and CI-only secret material were cleaned up.

## Privacy and scope boundaries retained

This increment does **not** add:
- Patient name, MRN, date of birth or demographic display.
- Patient search or cross-Hospital discovery.
- Signed note or amendment text, diagnoses, prescriptions, allergies, medication history, observations, results or other clinical content.
- Invoice, payment or patient-wise billing ledger history.
- Reception, billing, facility, PlatformOperator or IPD visibility.
- New permission codes, role grants or changed existing role mappings.

The timeline is not an authorization boundary. The API remains authoritative, and a UI confirmation step does not replace the required server-side permissions and resource-scope checks. Synthetic data was used for integrated acceptance.

## Remaining Patient Chart and clinical work

The delivered timeline is only the first read-only chart section. The following work remains independently scoped and must not be inferred from this milestone:

1. A complete Patient Chart information architecture and additional sections, each with an explicit permission and minimum-necessary data contract.
2. Doctor identity linking, professional credential verification and effective-dated Hospital/Department clinical privileges.
3. Consultation-to-prescription authoring/signing, cancellation/reissue lineage and pharmacy hand-off.
4. Any patient identity or patient-wise billing visibility changes, which remain gated by [HeapCare.Doc #254](https://github.com/HeapCare/HeapCare.Doc/issues/254).
5. Clinical workflow and privilege approval tracked by [HeapCare.Doc #245](https://github.com/HeapCare/HeapCare.Doc/issues/245), [HeapCare.Api #179](https://github.com/HeapCare/HeapCare.Api/issues/179), [HeapCare.Web #121](https://github.com/HeapCare/HeapCare.Web/issues/121) and [HeapCare.Local #57](https://github.com/HeapCare/HeapCare.Local/issues/57).
6. Manual OS/browser/assistive-technology testing and qualified WCAG 2.2 AA review under [HeapCare.Doc #201](https://github.com/HeapCare/HeapCare.Doc/issues/201).

## Completion interpretation

**Patient Chart visit-history foundation: delivered and integrated.**  
**Complete longitudinal Patient Chart: not complete.**  
**Doctor credentialing, clinical privileges and prescribing: not complete.**  
**Clinical-policy, privacy/legal, manual accessibility and production approvals: not supplied by these CI results.**

Do not use this milestone as evidence that HeapCare is ready for a clinical pilot or production deployment.
