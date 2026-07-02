from pathlib import Path
from secure_caseflow_toolkit.models import WorkflowRecord


class DocumentGenerationService:
    """Safe placeholder document generator.

    The real private application used protected templates. This public skeleton
    writes a simple text file with synthetic values only.
    """

    def generate_summary(self, record: WorkflowRecord, output_dir: Path) -> Path:
        output_dir.mkdir(parents=True, exist_ok=True)
        target = output_dir / "generated_document.txt"

        content = (
            "Secure Caseflow Toolkit\n"
            "Synthetic generated document\n\n"
            f"Record ID: {record.record_id}\n"
            f"Workflow Type: {record.workflow_type}\n"
            f"Status: {record.status}\n"
            f"Summary: {record.summary}\n"
            f"People Count: {len(record.people)}\n"
            f"Vehicle Count: {len(record.vehicles)}\n"
        )

        target.write_text(content, encoding="utf-8")
        return target
