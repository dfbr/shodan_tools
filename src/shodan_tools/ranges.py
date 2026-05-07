from __future__ import annotations

from ipaddress import ip_network
from pathlib import Path


def load_ranges(ranges_file: Path) -> list[str]:
    ranges: list[str] = []
    for raw_line in ranges_file.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        ranges.append(str(ip_network(line, strict=False)))

    if not ranges:
        raise ValueError(f"No valid network ranges found in {ranges_file}")

    return ranges