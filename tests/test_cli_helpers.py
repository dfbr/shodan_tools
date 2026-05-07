from shodan_tools.cli import _record_key


def test_record_key_uses_ip_port_transport() -> None:
    record = {"ip_str": "203.0.113.20", "port": 443, "transport": "tcp"}

    assert _record_key(record) == ("203.0.113.20", 443, "tcp")


def test_record_key_handles_missing_fields() -> None:
    record = {"ip_str": "203.0.113.20"}

    assert _record_key(record) == ("203.0.113.20", None, None)