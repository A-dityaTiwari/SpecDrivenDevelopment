## 1. Implement API Modifications

- [x] 1.1 Update `app/main.py`'s `/reports` endpoint to accept an optional `format` query parameter.
- [x] 1.2 Refactor the endpoint logic to branch the formatting logic if `format == 'csv'` vs standard JSON output.

## 2. Implement CSV Generation & Security

- [x] 2.1 Fetch the dataset using existing filtering, sorting, and pagination logic intact.
- [x] 2.2 Validate and serialize data elements using `ReportPublic.model_dump(mode='json')` to naturally exclude strict internal fields.
- [x] 2.3 Utilize `io.StringIO` and `csv.DictWriter` to build the CSV payload.
- [x] 2.4 Return a FastAPI `Response` configured with `media_type="text/csv"` containing the generated buffer.

## 3. Testing and Verification

- [x] 3.1 Write tests verifying the `/reports?format=csv` route returns HTTP 200 with `text/csv`.
- [x] 3.2 Ensure the generated CSV respects standard pagination (`limit=20`) when default.
- [x] 3.3 Assert `internal_id` and `owner_email` never leak into the CSV header nor rows.
- [x] 3.4 Verify sorting parameters function correctly affecting CSV payload row order.
