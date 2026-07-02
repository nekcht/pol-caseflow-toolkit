from pathlib import Path
from secure_caseflow_toolkit.models import WorkflowRecord
from secure_caseflow_toolkit.services.audit import AuditLogger
from secure_caseflow_toolkit.services.database import DatabaseService
from secure_caseflow_toolkit.services.document_generation import DocumentGenerationService
from secure_caseflow_toolkit.services.exporter import ExportService
from secure_caseflow_toolkit.services.validation import ValidationService


class WorkflowService:
    """Coordinates the sanitized workflow pipeline."""

    def __init__(
        self,
        database: DatabaseService,
        validator: ValidationService,
        document_generator: DocumentGenerationService,
        exporter: ExportService,
        audit_logger: AuditLogger,
        output_dir: Path,
    ) -> None:
        self.database = database
        self.validator = validator
        self.document_generator = document_generator
        self.exporter = exporter
        self.audit_logger = audit_logger
        self.output_dir = output_dir

    def process_record(self, record: WorkflowRecord) -> dict[str, Path]:
        self.validator.validate_record(record)
        self.audit_logger.write_event("validate_record", record.record_id)

        self.database.initialize()
        self.database.upsert_record(record)
        self.audit_logger.write_event("upsert_record", record.record_id)

        document_path = self.document_generator.generate_summary(record, self.output_dir)
        self.audit_logger.write_event("generate_document", record.record_id)

        export_path = self.exporter.export_records(self.database.list_records(), self.output_dir)
        self.audit_logger.write_event("export_records", record.record_id)

        return {
            "document": document_path,
            "export": export_path,
        }
