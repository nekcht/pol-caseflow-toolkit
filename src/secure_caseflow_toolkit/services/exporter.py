import csv
from pathlib import Path


class ExportService:
    """CSV export service for synthetic records."""

    def export_records(self, rows: list[dict[str, str]], output_dir: Path) -> Path:
        output_dir.mkdir(parents=True, exist_ok=True)
        target = output_dir / "records.csv"

        fieldnames = [
            "record_id",
            "workflow_type",
            "status",
            "created_at",
            "summary",
            "people_count",
            "vehicle_count",
        ]

        with target.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(rows)

        return target
