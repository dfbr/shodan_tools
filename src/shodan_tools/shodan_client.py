from __future__ import annotations

from collections.abc import Iterable
from typing import Any

import shodan


class ShodanSearchClient:
    def __init__(self, api_key: str) -> None:
        self._client = shodan.Shodan(api_key)

    def iter_search_results(self, query: str) -> Iterable[dict[str, Any]]:
        for record in self._client.search_cursor(query):
            yield dict(record)