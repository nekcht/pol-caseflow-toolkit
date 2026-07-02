from secure_caseflow_toolkit.models import WorkflowRecord


class ValidationError(ValueError):
    """Raised when a synthetic workflow record is invalid."""


class ValidationService:
    """Validation rules for the public skeleton."""

    allowed_statuses = {"draft", "validated", "exported", "archived"}

    def validate_record(self, record: WorkflowRecord) -> None:
        if not record.record_id.strip():
            raise ValidationError("record_id is required")

        if not record.workflow_type.strip():
            raise ValidationError("workflow_type is required")

        if record.status not in self.allowed_statuses:
            raise ValidationError(f"Unsupported status: {record.status}")

        if len(record.summary) < 10:
            raise ValidationError("summary must be at least 10 characters")
