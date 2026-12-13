from export import export_report


ROWS = [
    {"id": "S1", "name": "Ayesha", "pct": "84.0"},
    {"id": "S2", "name": "Bilal", "pct": "75"},
]


def test_export_report_csv() -> None:
    assert export_report(ROWS) == (
        "id,name,pct\r\n"
        "S1,Ayesha,84.0\r\n"
        "S2,Bilal,75\r\n"
    )


def test_export_report_json() -> None:
    assert export_report(ROWS, "json") == (
        '[{"id": "S1", "name": "Ayesha", "pct": "84.0"}, '
        '{"id": "S2", "name": "Bilal", "pct": "75"}]'
    )


def test_export_report_unknown_format() -> None:
    try:
        export_report(ROWS, "xml")
    except ValueError as error:
        assert str(error) == "unknown format: xml"
    else:
        raise AssertionError("expected ValueError")


def test_text_export() -> None:
    assert export_report(ROWS, "text") == (
        "S1 Ayesha 84.0\n"
        "S2 Bilal 75\n"
    )
