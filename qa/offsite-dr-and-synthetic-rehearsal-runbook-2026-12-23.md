# HeapCare Offsite Backup & Disaster Recovery Runbook (`M37`)

**Date:** 2026-12-23  
**Proposed Product Design Targets:** `RPO <= 15 minutes`, `RTO <= 60 minutes` (design objectives, not production SLA guarantees).  
**Status:** Local synthetic-data encrypted backup & PITR verification passed; **Live offsite DR drill remains PENDING production-like offsite environment and independent recovery key.**

## 1. Local Synthetic-Data Rehearsal Evidence
- **Command Executed:** `bash tests/backup-restore/verify-encrypted-local.sh` in `HeapCare.Database`
- **Measured Elapsed Time:** `3.426s` total (`1.47s` user, `0.71s` sys)
- **Result:** Passed — verified AES-256-CBC + HMAC encrypted archive generation, key separation, integrity verification, and PITR configuration checks using synthetic data only.

## 2. Production Offsite Backup & KMS Configuration Requirements
1. **Encryption & Key Separation:** Encrypt all `pg_dump` / WAL archives using an envelope DEK wrapped by the future legal entity's managed KMS/HSM KEK (`IKeyManagementService`). Never store KEK material alongside offsite archives.
2. **Offsite Replication:** Replicate encrypted base backups and continuous WAL segments to an immutable, region-separated offsite object store with object-lock enabled.
3. **Two-Person Recovery Gate:** Decryption/restore of production backups requires two distinct key custodians recorded in `KeyCustodyAuditEvent` (`Recovery`).

## 3. Live DR Drill Procedure (Pending Infrastructure)
1. Provision an isolated recovery PostgreSQL instance in the secondary environment.
2. Authorize two-person KMS recovery (`POST /api/v1/governance/kms/events`).
3. Restore base backup + replay WAL to target recovery timestamp (`pitr-rehearsal.sh`).
4. Verify EF Core schema compatibility, tenant isolation, and synthetic canary integrity.
5. Record measured RPO/RTO and deviations against the `<= 15m` / `<= 60m` targets.
