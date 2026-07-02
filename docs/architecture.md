# Architecture

This repository provides a sanitized, portfolio-safe skeleton of an internal desktop workflow toolkit.

## Layers

### Frontend layer

The real application used a desktop GUI. In this public skeleton, the frontend layer is represented by placeholder screen definitions only. These placeholders document the major UI areas without exposing real implementation details.

### Workflow service

The workflow service coordinates validation, persistence, document generation, export, and audit logging.

### Validation service

The validation service checks required fields, workflow state, and safe mock constraints before records are processed.

### Database service

The database service demonstrates SQLite-backed persistence using a synthetic schema. It does not represent the production schema.

### Document generation service

The document generation service demonstrates placeholder replacement into a safe text template. The real document templates are not included.

### Export service

The export service demonstrates CSV output. The original application supported spreadsheet-oriented exports, but this skeleton avoids external dependencies.

### Audit service

The audit service writes structured events to a local log file. The log format is synthetic and safe.

## Data flow

```text
User action
  -> GUI screen
  -> workflow service
  -> validation service
  -> database service
  -> document generation service
  -> export service
  -> audit logger
```

## Sanitization choices

The public version avoids:

- Real table names from production
- Real templates
- Real identifiers
- Real records
- Internal paths
- Credentials
- Infrastructure details
- Operational procedures
