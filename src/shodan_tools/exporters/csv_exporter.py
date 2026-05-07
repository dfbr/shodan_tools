from __future__ import annotations

import csv
from pathlib import Path
from typing import Any


CSV_FIELDS = [
    "ip_str",
    "port",
    "transport",
    "product",
    "version",
    "org",
    "isp",
    "hostnames",
    "matched_ranges",
    "timestamp",
]


def _flatten_record(record: dict[str, Any]) -> dict[str, Any]:
    flattened = {field: record.get(field) for field in CSV_FIELDS}
    flattened["hostnames"] = ";".join(record.get("hostnames", []) or [])
    flattened["matched_ranges"] = ";".join(record.get("matched_ranges", []) or [])
    return flattened


def export_csv(records: list[dict[str, Any]], output_path: Path) -> None:
    with output_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=CSV_FIELDS)
        writer.writeheader()
        for record in records:
            writer.writerow(_flatten_record(record))