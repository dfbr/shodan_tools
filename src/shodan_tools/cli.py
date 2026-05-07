from __future__ import annotations

from datetime import UTC, datetime
from pathlib import Path
from typing import Annotated

import typer

from shodan_tools.aggregator import merge_results
from shodan_tools.exporters import export_csv, export_json
from shodan_tools.keyring_store import get_api_key, set_api_key
from shodan_tools.query_builder import build_query, build_range_query
from shodan_tools.ranges import load_ranges
from shodan_tools.shodan_client import ShodanSearchClient

app = typer.Typer(help="Shodan tools for querying multiple network ranges")
auth_app = typer.Typer(help="Authentication commands")
app.add_typer(auth_app, name="auth")


def _timestamped_output_path(output_dir: Path, output_format: str) -> Path:
    timestamp = datetime.now(UTC).strftime("%Y%m%dT%H%M%SZ")
    extension = "json" if output_format == "json" else "csv"
    return output_dir / f"{timestamp}.{extension}"


def _metadata_sidecar_path(output_path: Path) -> Path:
    return output_path.with_suffix(f"{output_path.suffix}.metadata.json")


def _record_key(record: dict[str, object]) -> tuple[str, int | None, str | None]:
    return (
        str(record.get("ip_str", "")),
        record.get("port") if isinstance(record.get("port"), int) else None,
        str(record.get("transport", "")) or None,
    )


@auth_app.command("set-key")
def auth_set_key(
    api_key: Annotated[str | None, typer.Option("--api-key", prompt=True, hide_input=True)] = None,
) -> None:
    if not api_key:
        raise typer.BadParameter("An API key is required")
    set_api_key(api_key)
    typer.echo("Stored Shodan API key in keyring")


@app.command()
def search(
    ranges_file: Annotated[Path, typer.Option("--ranges-file", exists=True, file_okay=True, dir_okay=False, readable=True)],
    query: Annotated[str | None, typer.Option("--query")] = None,
    product: Annotated[str | None, typer.Option("--product")] = None,
    version: Annotated[str | None, typer.Option("--version")] = None,
    output_format: Annotated[str, typer.Option("--format", case_sensitive=False)] = "json",
    output_dir: Annotated[Path, typer.Option("--output-dir")] = Path("results"),
) -> None:
    if output_format not in {"json", "csv"}:
        raise typer.BadParameter("--format must be either 'json' or 'csv'")

    base_query = build_query(query=query, product=product, version=version)
    network_ranges = load_ranges(ranges_file)
    api_key = get_api_key()
    client = ShodanSearchClient(api_key)

    output_dir.mkdir(parents=True, exist_ok=True)

    source_queries: list[str] = []
    collected_records: list[dict[str, object]] = []
    per_range_stats: list[dict[str, object]] = []
    dedupe_key_to_ranges: dict[tuple[str, int | None, str | None], set[str]] = {}
    with typer.progressbar(
        network_ranges,
        label="Querying ranges",
        show_pos=True,
        show_eta=False,
    ) as progress_ranges:
        for network_range in progress_ranges:
            range_query = build_range_query(base_query, network_range)
            source_queries.append(range_query)
            range_raw_count = 0
            for record in client.iter_search_results(range_query):
                range_raw_count += 1
                matched_ranges = sorted(set(record.get("matched_ranges", [])) | {network_range})
                record["matched_ranges"] = matched_ranges
                collected_records.append(record)
                record_key = _record_key(record)
                matched_range_set = dedupe_key_to_ranges.setdefault(record_key, set())
                matched_range_set.add(network_range)

            range_deduped_count = sum(1 for matched_ranges in dedupe_key_to_ranges.values() if network_range in matched_ranges)
            per_range_stats.append(
                {
                    "range": network_range,
                    "query": range_query,
                    "raw_hits": range_raw_count,
                    "deduped_hits": range_deduped_count,
                }
            )

    merged_records = merge_results(collected_records)
    output_path = _timestamped_output_path(output_dir, output_format)

    payload = {
        "metadata": {
            "generated_at": datetime.now(UTC).isoformat(),
            "query": base_query,
            "ranges_file": str(ranges_file),
            "ranges": network_ranges,
            "output_format": output_format,
            "result_count": len(merged_records),
            "raw_result_count": len(collected_records),
            "source_queries": source_queries,
            "per_range_stats": per_range_stats,
            "output_file": str(output_path),
        },
        "results": merged_records,
    }

    if output_format == "json":
        export_json(payload, output_path)
    else:
        export_csv(merged_records, output_path)
        export_json(payload["metadata"], _metadata_sidecar_path(output_path))

    typer.echo(f"Saved {len(merged_records)} results to {output_path}")
    if output_format == "csv":
        typer.echo(f"Saved metadata to {_metadata_sidecar_path(output_path)}")


if __name__ == "__main__":
    app()