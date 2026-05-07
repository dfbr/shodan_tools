from shodan_tools.aggregator import merge_results


def test_merge_results_deduplicates_and_merges_ranges() -> None:
    records = [
        {"ip_str": "203.0.113.1", "port": 80, "transport": "tcp", "matched_ranges": ["192.0.2.0/24"]},
        {"ip_str": "203.0.113.1", "port": 80, "transport": "tcp", "matched_ranges": ["198.51.100.0/24"]},
    ]

    merged = merge_results(records)

    assert len(merged) == 1
    assert merged[0]["matched_ranges"] == ["192.0.2.0/24", "198.51.100.0/24"]