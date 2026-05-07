from shodan_tools.query_builder import build_query, build_range_query


def test_build_query_from_structured_fields() -> None:
    assert build_query(query=None, product="Apache", version="3.2.4") == 'product:"Apache" version:"3.2.4"'


def test_build_query_quotes_whitespace_and_escapes_quotes() -> None:
    assert build_query(query=None, product='Apache "httpd"', version=None) == 'product:"Apache \\"httpd\\""'


def test_build_range_query() -> None:
    assert build_range_query("product:Apache", "192.0.2.0/24") == "product:Apache net:192.0.2.0/24"