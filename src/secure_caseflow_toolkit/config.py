from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class AppConfig:
    """Safe demo configuration.

    No internal paths, credentials, endpoints, or organization-specific settings
    are included in this public skeleton.
    """

    app_name: str = "Secure Caseflow Toolkit"
    output_dir: Path = Path("output")
    database_name: str = "demo.sqlite"
    audit_log_name: str = "audit.log"

    @property
    def database_path(self) -> Path:
        return self.output_dir / self.database_name

    @property
    def audit_log_path(self) -> Path:
        return self.output_dir / self.audit_log_name
