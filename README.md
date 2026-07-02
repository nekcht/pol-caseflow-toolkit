# Secure Caseflow Toolkit

A portfolio-safe skeleton of a desktop workflow and casefile-management toolkit for sensitive internal operations.

This repository is intentionally sanitized. It contains only a mock architecture, redacted screenshots, synthetic sample data, and non-operational code. It does not include production source code, real records, internal templates, credentials, network paths, database files, or sensitive configuration.

## Screenshots

The screenshots below are redacted. Names, identifiers, operational entries, organization details, registration values, and other sensitive fields have been blurred or removed.

### Structured case workflow

![Structured case workflow](screenshots/01-redacted-case-workflow.png)

### Controlled records table

![Controlled records table](screenshots/02-redacted-records-table.png)

### Protocol and registry view

![Protocol and registry view](screenshots/03-redacted-protocol-view.png)

### Reference-data management dialog

![Reference-data management dialog](screenshots/04-redacted-reference-data-dialog.png)

## What this project demonstrates

This skeleton represents the engineering ideas behind a real internal desktop application suite:

- Structured casefile and workflow data entry
- Protocol-book and registry-style record management
- Guided forms for operational users
- Local SQLite persistence
- Validation before controlled actions
- Audit-oriented logging
- Document-generation pipeline design
- Excel or CSV export concepts
- Backup and recovery workflows
- Modular Python architecture
- Separation between frontend, service, model, and utility layers

## What is not included

This public version does not include:

- Real operational source code
- Real personal data
- Real case records
- Real database files
- Real document templates
- Real credentials
- Internal paths or infrastructure details
- Sensitive configuration
- Any code that can reproduce production workflows

## Repository structure

```text
secure-caseflow-toolkit/
├── README.md
├── LICENSE
├── pyproject.toml
├── requirements.txt
├── screenshots/
│   ├── 01-redacted-case-workflow.png
│   ├── 02-redacted-records-table.png
│   ├── 03-redacted-protocol-view.png
│   └── 04-redacted-reference-data-dialog.png
├── docs/
│   ├── architecture.md
│   └── privacy-redaction.md
├── examples/
│   └── mock_records.json
├── src/
│   └── secure_caseflow_toolkit/
│       ├── app.py
│       ├── config.py
│       ├── models.py
│       ├── frontend/
│       │   └── placeholders.py
│       └── services/
│           ├── audit.py
│           ├── database.py
│           ├── document_generation.py
│           ├── exporter.py
│           ├── validation.py
│           └── workflow.py
└── tests/
    └── test_validation.py
```

## Architecture

```mermaid
flowchart LR
    A[Desktop GUI Layer] --> B[Workflow Service]
    B --> C[Validation Service]
    B --> D[Database Service]
    B --> E[Document Generation Service]
    B --> F[Export Service]
    B --> G[Audit Logger]
    D --> H[(SQLite)]
    E --> I[Mock Templates]
    F --> J[CSV or Excel-style Output]
```

## Core design principles

### Privacy-first design

The original system supported sensitive workflows, so this portfolio version avoids exposing any operational details. Screenshots are redacted and all sample data is synthetic.

### Controlled execution

Administrative actions such as record finalization, exports, resets, and backups are modeled as explicit service calls. This makes the workflow easier to test, log, and restrict.

### Structured data entry

The application concept uses structured models instead of free-text records wherever possible. This improves validation, searchability, export quality, and document consistency.

### Local-first resilience

A local SQLite-backed design is represented in the skeleton because it is simple to deploy, easy to back up, and practical for internal desktop utilities.

### Audit-oriented records

The skeleton includes an audit service that writes clear events for workflow actions. This mirrors the principle of traceability without exposing real logs.

## Running the mock skeleton

This skeleton uses the Python standard library only.

```bash
python -m secure_caseflow_toolkit.app
```

This creates a local `output/` folder with:

- `demo.sqlite`
- `audit.log`
- `records.csv`
- `generated_document.txt`

All generated values are synthetic and safe for demonstration.

## Example output

```text
Created demo database
Inserted synthetic workflow record
Validated mock case record
Generated mock document
Exported records to CSV
Wrote audit events
```

## Suggested portfolio description

Secure Caseflow Toolkit is a sanitized portfolio showcase of a Python desktop workflow application built for sensitive internal administrative operations. It demonstrates structured records, validation, local persistence, export workflows, template-driven document generation, logging, and backup-oriented design without exposing operational code or data.

## Security note for reviewers

This repository is intentionally incomplete. Its purpose is to demonstrate software architecture and engineering judgment, not to provide a deployable public application.

The screenshots and examples have been redacted, recreated, or populated with mock values to prevent disclosure of sensitive information.

## License

This sanitized skeleton is provided under the Apache License 2.0.
