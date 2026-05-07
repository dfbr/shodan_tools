from __future__ import annotations


def _quote_term_value(value: str) -> str:
    escaped = value.strip().replace('"', '\\"')
    return f'"{escaped}"'


def build_query(*, query: str | None, product: str | None, version: str | None) -> str:
    if query:
        return query.strip()

    terms: list[str] = []
    if product:
        terms.append(f"product:{_quote_term_value(product)}")
    if version:
        terms.append(f"version:{_quote_term_value(version)}")

    built_query = " ".join(terms).strip()
    if not built_query:
        raise ValueError("Provide either --query or at least one structured filter such as --product or --version")

    return built_query


def build_range_query(base_query: str, network_range: str) -> str:
    return f"{base_query} net:{network_range}".strip()