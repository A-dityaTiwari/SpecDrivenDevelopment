## Why

Users need the ability to export the reports currently showing on their screen to a CSV format so that they can download and manipulate the data externally.

## What Changes

- Add a way to export currently showing reports to CSV format.
- Ensure that the exported CSV accurately reflects any active filters (status, date ranges) and sorts applied to the view.
- Strictly adhere to RFC 4180 for CSV output, utilizing the standard library `csv` module.
- Guarantee that internal-only fields (`internal_id`, `owner_email`) are NOT present in the CSV output.

## Capabilities

### New Capabilities
<!-- Capabilities being introduced. Replace <name> with kebab-case identifier (e.g., user-auth, data-export, api-rate-limiting). Each creates specs/<name>/spec.md -->

### Modified Capabilities
- `reports`: Add new requirement to allow exporting filtered/sorted reports as a CSV document.

## Impact

- API endpoints in `app/` (e.g. `main.py`) to support CSV formatting natively (like a `?format=csv` parameter or `Accept: text/csv` header depending on design choice).
- Tests in `tests/` to verify CSV validity and data safety / omissions.
