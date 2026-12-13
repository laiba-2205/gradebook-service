import csv
import io
import json


def export_report(rows: list[dict[str, object]], fmt: str = "csv") -> str:
    if fmt == "csv":
        output = io.StringIO(newline="")
        writer = csv.DictWriter(output, fieldnames=["id", "name", "pct"])
        writer.writeheader()
        writer.writerows(rows)
        return output.getvalue()
    if fmt == "json":
        return json.dumps(rows)
    raise ValueError(f"unknown format: {fmt}")
