"""FastAPI HTTP layer for the Reports app."""

from __future__ import annotations

from datetime import datetime
import csv
import io

from fastapi import FastAPI, HTTPException, Query, Response

from app.models import ReportListResponse, ReportPublic, ReportStatus
from app.reports import query

app = FastAPI(title="SDD Workshop — Reports API", version="0.1.0")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/reports", response_model=ReportListResponse)
def list_reports(
    status: ReportStatus | None = Query(None, description="Filter by status"),
    date_from: datetime | None = Query(None, description="Lower bound on created_at (inclusive)"),
    date_to: datetime | None = Query(None, description="Upper bound on created_at (inclusive)"),
    sort: str = Query("created_at", description="Sort field"),
    descending: bool = Query(True, description="Sort descending"),
    offset: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=200),
    format: str | None = Query(None, description="Output format, e.g. 'csv'"),
) -> ReportListResponse:
    """Return a paginated list of reports.

    Public fields only — `internal_id` and `owner_email` are stripped via
    `ReportPublic.from_internal`.
    """

    try:
        rows = query(
            status=status,
            date_from=date_from,
            date_to=date_to,
            sort=sort,
            descending=descending,
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e)) from e

    page = rows[offset : offset + limit]
    results = [ReportPublic.from_internal(r) for r in page]

    if format == "csv":
        output = io.StringIO()
        keys = list(ReportPublic.model_fields.keys())
        writer = csv.DictWriter(output, fieldnames=keys)
        writer.writeheader()
        for r in results:
            writer.writerow(r.model_dump(mode='json'))
        return Response(
            content=output.getvalue(),
            media_type="text/csv",
            headers={"Content-Disposition": 'attachment; filename="reports.csv"'}
        )

    return ReportListResponse(
        items=results,
        total=len(rows),
        offset=offset,
        limit=limit,
    )
