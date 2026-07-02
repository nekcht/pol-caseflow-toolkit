from datetime import datetime
from pathlib import Path


class AuditLogger:
    """Simple audit logger for synthetic events."""

    def __init__(self, log_path: Path) -> None:
        self.log_path = log_path
        self.log_path.parent.mkdir(parents=True, exist_ok=True)

    def write_event(self, action: str, record_id: str, result: str = "ok") -> None:
        timestamp = datetime.utcnow().isoformat(timespec="seconds")
        line = f"{timestamp} | action={action} | record_id={record_id} | result={result}\n"
        with self.log_path.open("a", encoding="utf-8") as handle:
            handle.write(line)
