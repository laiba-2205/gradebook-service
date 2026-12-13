import csv
import io
import json


def to_csv(rows: list[dict[str, object]]) -> str:
    output = io.StringIO(newline="")
    writer = csv.DictWriter(output, fieldnames=["id", "name", "pct"])
    writer.writeheader()
    writer.writerows(rows)
    return output.getvalue()


def to_json(rows: list[dict[str, object]]) -> str:
    return json.dumps(rows)


def to_text(rows: list[dict[str, object]]) -> str:
    return "".join(
        f"{row['id']} {row['name']} {row['pct']}\n"
        for row in rows
    )


FORMATTERS = {
    "csv": to_csv,
    "json": to_json,
    "text": to_text,
}


def render(rows: list[dict[str, object]], fmt: str) -> str:
    formatter = FORMATTERS.get(fmt)
    if formatter is None:
        raise ValueError(f"unknown format: {fmt}")
    return formatter(rows)


def export_report(rows: list[dict[str, object]], fmt: str = "csv") -> str:
    return render(rows, fmt)
