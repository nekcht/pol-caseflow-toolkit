import sqlite3
from pathlib import Path
from secure_caseflow_toolkit.models import WorkflowRecord


class DatabaseService:
    """SQLite persistence service using a synthetic schema."""

    def __init__(self, database_path: Path) -> None:
        self.database_path = database_path
        self.database_path.parent.mkdir(parents=True, exist_ok=True)

    def initialize(self) -> None:
        with sqlite3.connect(self.database_path) as connection:
            connection.execute(
                """
                CREATE TABLE IF NOT EXISTS workflow_records (
                    record_id TEXT PRIMARY KEY,
                    workflow_type TEXT NOT NULL,
                    status TEXT NOT NULL,
                    created_at TEXT NOT NULL,
                    summary TEXT NOT NULL,
                    people_count INTEGER NOT NULL,
                    vehicle_count INTEGER NOT NULL
                )
                """
            )
            connection.commit()

    def upsert_record(self, record: WorkflowRecord) -> None:
        row = record.to_row()
        with sqlite3.connect(self.database_path) as connection:
            connection.execute(
                """
                INSERT INTO workflow_records (
                    record_id,
                    workflow_type,
                    status,
                    created_at,
                    summary,
                    people_count,
                    vehicle_count
                )
                VALUES (?, ?, ?, ?, ?, ?, ?)
                ON CONFLICT(record_id) DO UPDATE SET
                    workflow_type = excluded.workflow_type,
                    status = excluded.status,
                    created_at = excluded.created_at,
                    summary = excluded.summary,
                    people_count = excluded.people_count,
                    vehicle_count = excluded.vehicle_count
                """,
                (
                    row["record_id"],
                    row["workflow_type"],
                    row["status"],
                    row["created_at"],
                    row["summary"],
                    int(row["people_count"]),
                    int(row["vehicle_count"]),
                ),
            )
            connection.commit()

    def list_records(self) -> list[dict[str, str]]:
        with sqlite3.connect(self.database_path) as connection:
            connection.row_factory = sqlite3.Row
            rows = connection.execute(
                """
                SELECT
                    record_id,
                    workflow_type,
                    status,
                    created_at,
                    summary,
                    people_count,
                    vehicle_count
                FROM workflow_records
                ORDER BY created_at
                """
            ).fetchall()
            return [dict(row) for row in rows]
