from pathlib import Path

from shodan_tools.cli import _metadata_sidecar_path


def test_metadata_sidecar_path_uses_csv_stem() -> None:
    output_path = Path("results/20260507T120000Z.csv")

    assert _metadata_sidecar_path(output_path) == Path("results/20260507T120000Z.csv.metadata.json")