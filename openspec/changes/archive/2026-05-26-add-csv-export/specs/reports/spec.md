## ADDED Requirements

### Requirement: Export reports as CSV
THE system SHALL support exporting the reports list as an RFC 4180 compliant CSV document via the `GET /reports` endpoint when the `format=csv` query parameter is provided. The output MUST respect all filtering, sorting, and pagination logic, and MUST completely omit any internal-only fields (`internal_id`, `owner_email`).

#### Scenario: CSV export with default pagination
- **WHEN** the user calls `GET /reports?format=csv`
- **THEN** the response `Content-Type` SHALL be `text/csv`
- **AND** the payload SHALL be a valid CSV string containing up to 20 items (matching default pagination)
- **AND** the headers row and data rows SHALL NOT contain `internal_id` or `owner_email`

#### Scenario: CSV export with applied filters and sorts
- **WHEN** the user calls `GET /reports?format=csv&status=approved&sort=created_at&descending=true`
- **THEN** every returned data row in the CSV SHALL have a status of `approved`
- **AND** the data rows SHALL be sorted by `created_at` in descending order
