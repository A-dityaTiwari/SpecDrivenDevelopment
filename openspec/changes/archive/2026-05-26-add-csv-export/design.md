## Context

The Reports system currently offers REST API access to report datasets via `GET /reports` in JSON serialization. Our users now require the ability to export the current view (including filters and sorts) to an offline CSV format for external analysis.

## Goals / Non-Goals

**Goals:**
- Expose the report data dynamically as a CSV format compliant with RFC 4180.
- Allow existing filtering, sorting, and pagination parameters to work natively with the CSV output.
- Hide `internal_id` and `owner_email` securely in the CSV output.

**Non-Goals:**
- Rendering to Excel (.xlsx) files.
- Exporting as PDFs.
- Creating a background job mechanism (all CSV exports execute synchronously).

## Decisions

**Endpoint Integration**
Instead of establishing a novel standalone endpoint (such as `GET /reports/csv`), we'll enrich the current `GET /reports` endpoint. It will accept a query parameter `format=csv` (or appropriately inspect `Accept: text/csv`). This prevents duplication of query parameters required for filtering and sorting.

**CSV Assembly**
We will convert our data into CSV using the standard library `io.StringIO` combined with `csv.DictWriter`. Data rows will be generated strictly via Pydantic using `.model_dump(mode='json')` on our `ReportPublic` instances so that internal fields are naturally excluded and datetime objects become ISO 8601 strings. The resulting string buffer will be returned through a FastAPI `Response` with `media_type="text/csv"` and a `Content-Disposition` header denoting a file attachment.

## Risks / Trade-offs

- **Data Leakage Risk** ΓåÆ *Mitigation*: We must rely strictly on the `*Public` Pydantic models for CSV source material rather than raw internal DB dicts. This aligns precisely with how the JSON response is structured, ensuring security parity.
- **Formatting inconsistencies** ΓåÆ *Mitigation*: Serializing complex fields natively by passing `mode='json'` when dumping Pydantic models.
