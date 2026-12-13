import csv
import io
import json
from collections.abc import Callable, Mapping, Sequence


def to_csv(rows: Sequence[Mapping[str, object]]) -> str:
    output = io.StringIO(newline="")
    writer = csv.DictWriter(output, fieldnames=["id", "name", "pct"])
    writer.writeheader()
    writer.writerows(rows)
    return output.getvalue()


def to_json(rows: Sequence[Mapping[str, object]]) -> str:
    return json.dumps(rows)


def to_text(rows: Sequence[Mapping[str, object]]) -> str:
    return "".join(
        f"{row['id']} {row['name']} {row['pct']}\n"
        for row in rows
    )


FORMATTERS = {
    "csv": to_csv,
    "json": to_json,
    "text": to_text,
}


def render(rows: Sequence[Mapping[str, object]], fmt: str) -> str:
    formatter = FORMATTERS.get(fmt)
    if formatter is None:
        raise ValueError(f"unknown format: {fmt}")
    return formatter(rows)


def write_file(path: str, text: str) -> None:
    with open(path, "w", encoding="utf-8", newline="") as report_file:
        report_file.write(text)


def export_report(
    rows: Sequence[Mapping[str, object]],
    fmt: str = "csv",
    path: str = "report.csv",
    write: Callable[[str, str], None] = write_file,
) -> str:
    text = render(rows, fmt)
    write(path, text)
    return text
