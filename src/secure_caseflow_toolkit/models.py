from dataclasses import dataclass, field
from datetime import datetime
from typing import Any


@dataclass
class PersonRecord:
    """Synthetic person-like record used only for demo purposes."""

    role: str
    display_name: str = "Redacted Person"
    identifier: str = "REDACTED"


@dataclass
class VehicleRecord:
    """Synthetic vehicle-like record used only for demo purposes."""

    category: str
    reference: str = "REDACTED"
    description: str = "Synthetic vehicle record"


@dataclass
class WorkflowRecord:
    """Generic workflow record for the public skeleton."""

    record_id: str
    workflow_type: str
    status: str = "draft"
    created_at: datetime = field(default_factory=datetime.utcnow)
    summary: str = "Synthetic workflow record"
    people: list[PersonRecord] = field(default_factory=list)
    vehicles: list[VehicleRecord] = field(default_factory=list)
    metadata: dict[str, Any] = field(default_factory=dict)

    def to_row(self) -> dict[str, str]:
        return {
            "record_id": self.record_id,
            "workflow_type": self.workflow_type,
            "status": self.status,
            "created_at": self.created_at.isoformat(timespec="seconds"),
            "summary": self.summary,
            "people_count": str(len(self.people)),
            "vehicle_count": str(len(self.vehicles)),
        }
