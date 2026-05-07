from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any


@dataclass(slots=True)
class SearchOptions:
    query: str
    ranges_file: Path
    output_format: str
    output_dir: Path


@dataclass(slots=True)
class SearchMetadata:
    generated_at: str
    query: str
    ranges_file: str
    ranges: list[str]
    output_format: str
    result_count: int
    source_queries: list[str]


JSONRecord = dict[str, Any]