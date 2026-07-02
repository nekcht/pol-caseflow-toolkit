import unittest

from secure_caseflow_toolkit.models import WorkflowRecord
from secure_caseflow_toolkit.services.validation import ValidationError, ValidationService


class ValidationServiceTests(unittest.TestCase):
    def test_valid_record_passes_validation(self):
        record = WorkflowRecord(
            record_id="DEMO-TEST",
            workflow_type="case_workflow",
            summary="Synthetic record used for validation testing",
        )

        ValidationService().validate_record(record)

    def test_invalid_status_raises_error(self):
        record = WorkflowRecord(
            record_id="DEMO-TEST",
            workflow_type="case_workflow",
            status="unknown",
            summary="Synthetic record used for validation testing",
        )

        with self.assertRaises(ValidationError):
            ValidationService().validate_record(record)


if __name__ == "__main__":
    unittest.main()
