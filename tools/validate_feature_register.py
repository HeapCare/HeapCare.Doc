#!/usr/bin/env python3
"""Validate the current 40-module feature-register invariants.

Historical checkpoint prose may retain earlier row counts. This check only
counts the atomic feature table and verifies that M36/M37 rows retain links to
their Local verification evidence.
"""

from __future__ import annotations

import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REGISTER = ROOT / "product" / "feature-register.md"
EXPECTED_MODULES = {f"M{number:02d}" for number in range(1, 41)}
EXPECTED_ATOMIC_ROWS = 109
EVIDENCE_ROWS = {
    "HC-M36-001",
    "HC-M36-002",
    "HC-M37-001",
    "HC-M37-002",
}


def main() -> int:
    text = REGISTER.read_text(encoding="utf-8")
    rows = re.findall(r"^\|\s+(HC-M\d{2}-\d{3})\s+\|.*$", text, re.MULTILINE)
    unique_rows = set(rows)
    modules = {feature_id.split("-")[1] for feature_id in unique_rows}

    errors: list[str] = []
    if len(rows) != EXPECTED_ATOMIC_ROWS:
        errors.append(
            f"atomic feature table has {len(rows)} rows; expected {EXPECTED_ATOMIC_ROWS}"
        )
    if len(unique_rows) != len(rows):
        errors.append("atomic feature IDs are duplicated")
    if modules != EXPECTED_MODULES:
        errors.append(
            "module coverage mismatch: "
            f"missing={sorted(EXPECTED_MODULES - modules)}, "
            f"unexpected={sorted(modules - EXPECTED_MODULES)}"
        )

    row_by_id = {
        match.group(1): match.group(0)
        for match in re.finditer(
            r"^\|\s+(HC-M\d{2}-\d{3})\s+\|.*$", text, re.MULTILINE
        )
    }
    for feature_id in sorted(EVIDENCE_ROWS):
        row = row_by_id.get(feature_id)
        if row is None:
            errors.append(f"missing traceability row: {feature_id}")
            continue
        if "Local" not in row or "actions/runs/" not in row:
            errors.append(
                f"{feature_id} must retain a HeapCare.Local workflow-run link"
            )

    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1

    print(
        f"OK: {len(unique_rows)} unique atomic rows cover all 40 modules; "
        "M36/M37 evidence rows retain Local workflow links."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
