from secure_caseflow_toolkit.config import AppConfig
from secure_caseflow_toolkit.models import PersonRecord, VehicleRecord, WorkflowRecord
from secure_caseflow_toolkit.services.audit import AuditLogger
from secure_caseflow_toolkit.services.database import DatabaseService
from secure_caseflow_toolkit.services.document_generation import DocumentGenerationService
from secure_caseflow_toolkit.services.exporter import ExportService
from secure_caseflow_toolkit.services.validation import ValidationService
from secure_caseflow_toolkit.services.workflow import WorkflowService


def build_demo_record() -> WorkflowRecord:
    return WorkflowRecord(
        record_id="DEMO-0001",
        workflow_type="case_workflow",
        status="validated",
        summary="Synthetic workflow record for portfolio demonstration",
        people=[
            PersonRecord(role="operator"),
            PersonRecord(role="reviewer"),
        ],
        vehicles=[
            VehicleRecord(category="reference_vehicle"),
        ],
        metadata={"source": "synthetic"},
    )


def main() -> int:
    config = AppConfig()
    config.output_dir.mkdir(parents=True, exist_ok=True)

    workflow = WorkflowService(
        database=DatabaseService(config.database_path),
        validator=ValidationService(),
        document_generator=DocumentGenerationService(),
        exporter=ExportService(),
        audit_logger=AuditLogger(config.audit_log_path),
        output_dir=config.output_dir,
    )

    result = workflow.process_record(build_demo_record())

    print("Created demo database")
    print("Inserted synthetic workflow record")
    print("Validated mock case record")
    print(f"Generated mock document: {result['document']}")
    print(f"Exported records to CSV: {result['export']}")
    print(f"Wrote audit events: {config.audit_log_path}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
