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


def test_export_report_passes_csv_text_to_writer() -> None:
    writes: list[tuple[str, str]] = []
    csv_text = "id,name,pct\r\nS1,Ayesha,84.0\r\nS2,Bilal,75\r\n"

    def fake_writer(path: str, text: str) -> None:
        writes.append((path, text))

    result = export_report(ROWS, "csv", "report.csv", fake_writer)

    assert result == csv_text
    assert writes == [("report.csv", csv_text)]


def test_export_report_unknown_format_does_not_write() -> None:
    writes: list[tuple[str, str]] = []

    def fake_writer(path: str, text: str) -> None:
        writes.append((path, text))

    try:
        export_report(ROWS, "xml", "report.xml", fake_writer)
    except ValueError as error:
        assert str(error) == "unknown format: xml"
    else:
        raise AssertionError("expected ValueError")

    assert writes == []
