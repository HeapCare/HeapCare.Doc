# Feature-register traceability audit — 20 December 2026

## Scope

This audit compares the `HeapCare.Local` `main` checkout with the canonical
40-module register and the HC-M36/M37 atomic rows in this repository. It is a
traceability check, not a new product milestone or a replacement for the
existing M36/M37 acceptance evidence.

## Findings

- `HeapCare.Local` `main` is at `1c29ba082455d4bdb1f0635deb04a690e950d768`.
  M36 (`32f1ccfb9558f27baa5342aa2cb44527053aaaef`) and M37
  (`ac76efb14a0e2f242dec0dfb1f385e4101d62095`) are ancestors of that
  checkout.
- The existing HC-M36-001, HC-M36-002 and HC-M37-001 rows already contain the
  merged Local SHAs and workflow-run links. HC-M37-002 claimed a post-merge
  restore verification but lacked the existing run link; it now points to
  Local run `#50350873598`. HC-M37-003 remains a planned capability with no
  claimed verification. No duplicate M36/M37 evidence is added here.
- The atomic feature table contains 109 unique feature IDs and covers M01
  through M40 exactly once or more as applicable. The current module maturity
  labels remain 13 Partial, 25 Planned and 2 Deferred / optional.
- Several older, dated checkpoint paragraphs still say 108 rows. Those values
  are historical snapshots and are intentionally retained. The current
  checkpoint wording now explicitly identifies 109 as the live table count.

## Guard added

`tools/validate_feature_register.py` checks the live atomic table count,
duplicate IDs, complete M01–M40 coverage, and the presence of Local workflow
links on M36/M37 rows that claim verification evidence. Run it from the
repository root:

```bash
python3 tools/validate_feature_register.py
```

The check passed during this audit.

## Acceptance boundary

This audit does not change product policy, grant permissions, mark any whole
module complete, or turn local observability/backup checks into production
SLO, DR, RTO/RPO, encryption, off-site retention, or hospital-approval
evidence.
