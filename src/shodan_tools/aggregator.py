from __future__ import annotations

from collections.abc import Iterable
from typing import Any


def merge_results(records: Iterable[dict[str, Any]]) -> list[dict[str, Any]]:
    deduped: dict[tuple[str, int | None, str | None], dict[str, Any]] = {}

    for record in records:
        record_copy = dict(record)
        key = (
            str(record_copy.get("ip_str", "")),
            record_copy.get("port"),
            str(record_copy.get("transport", "")) or None,
        )
        existing = deduped.get(key)
        if existing is None:
            deduped[key] = record_copy
            continue

        existing_ranges = set(existing.get("matched_ranges", []))
        existing_ranges.update(record_copy.get("matched_ranges", []))
        existing["matched_ranges"] = sorted(existing_ranges)

    return list(deduped.values())