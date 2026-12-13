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


def export_report(rows: list[dict[str, object]], fmt: str = "csv") -> str:
    if fmt == "csv":
        return to_csv(rows)
    if fmt == "json":
        return to_json(rows)
    raise ValueError(f"unknown format: {fmt}")
