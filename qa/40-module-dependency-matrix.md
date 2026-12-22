# HeapCare 40-Module Dependency Matrix

| Module Group | Upstream Dependencies | Downstream Consumers | Shared Libraries | External / Governance Gate |
|---|---|---|---|---|
| M01–M02 (Platform & IAM) | PostgreSQL, Keycloak OIDC | All M03–M40 | `ApiClient`, `Observability`, `Caching` | Org boundary & clinical privilege (`#245`) |
| M03–M05 (Patient, Appt, OPD) | M01–M02 | M06, M08, M12–M14, M17 | `Observability`, `Caching` | MPI merge SOP, ADR-022 |
| M06–M11 (IPD, ED, Chart, Nursing, OT, ICU) | M01–M05, Facilities/Beds | M12–M15, M17, M29 | `Observability` | `#200` IPD policy, WHO OT policy, Nursing MAR SOP |
| M12–M16 (LIS, RIS, Pharmacy, Blood Bank, Specialty) | M03, M05, M06 | M08, M09, M17, M20, M29 | `Observability` | NBTC licence, Pharmacist sign-off |
| M17–M20 (Billing, Insurance, GL, Procurement) | M05, M06, M14 | M29, M35 | `Observability`, `Caching` | `#254` billing identity, GST/statutory rules |
| M21, M36, M37 (Facilities, OTel, DR) | M01, PostgreSQL | All runtime services | `HeapCare.Database`, `HeapCare.Observability` | KMS custody, offsite DR drill |
| M22–M25, M30, M38–M39 (HR, Portal, CRM, Telemed, Interop, AI, IoT) | M01, M03, M32 (`TenantEntitlement`) | M29 | `ApiClient`, `Observability` | **M22/M23/M38/M39 Gate-Locked; `OtpService` Hold** |
| M26–M29, M31–M35, M40 (Quality, Safety, Legal, KPIs, Security, Privacy, SLA, Docs, Commercial, UX) | M01–M21 | Governance & Executive Reporting | `Observability` | DPO/DPDP, Legal, NABH committee sign-offs |
