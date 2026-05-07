from pathlib import Path

from shodan_tools.ranges import load_ranges


def test_load_ranges_skips_comments_and_normalizes(tmp_path: Path) -> None:
    ranges_file = tmp_path / "ranges.txt"
    ranges_file.write_text("# note\n192.0.2.7/24\n\n198.51.100.0/24\n", encoding="utf-8")

    assert load_ranges(ranges_file) == ["192.0.2.0/24", "198.51.100.0/24"]