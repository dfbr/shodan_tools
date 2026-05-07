from __future__ import annotations

import json
from pathlib import Path
from typing import Any


def export_json(payload: dict[str, Any], output_path: Path) -> None:
    output_path.write_text(json.dumps(payload, indent=2, sort_keys=True), encoding="utf-8")