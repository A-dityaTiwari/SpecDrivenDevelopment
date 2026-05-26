"""Tests for the feature to export reports as a CSV."""

from __future__ import annotations

import csv
import io
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_csv_export_returns_csv_format() -> None:
    r = client.get("/reports", params={"format": "csv"})
    assert r.status_code == 200
    assert r.headers["content-type"].startswith("text/csv")
    assert "attachment; filename=" in r.headers["content-disposition"]


def test_csv_export_respects_default_pagination() -> None:
    r = client.get("/reports", params={"format": "csv"})
    text_content = r.text
    rows = list(csv.DictReader(io.StringIO(text_content)))
    assert len(rows) == 20


def test_csv_export_omits_internal_fields() -> None:
    r = client.get("/reports", params={"format": "csv", "limit": 200})
    assert r.status_code == 200
    text_content = r.text
    assert "internal_id" not in text_content
    assert "owner_email" not in text_content

    reader = csv.DictReader(io.StringIO(text_content))
    assert reader.fieldnames is not None
    assert "internal_id" not in reader.fieldnames
    assert "owner_email" not in reader.fieldnames


def test_csv_export_respects_sorting_and_filtering() -> None:
    r = client.get("/reports", params={
        "format": "csv", 
        "status": "approved", 
        "sort": "created_at", 
        "descending": "true",
        "limit": 200
    })
    
    assert r.status_code == 200
    reader = list(csv.DictReader(io.StringIO(r.text)))
    
    assert len(reader) > 0
    # verify all are approved
    assert all(row["status"] == "approved" for row in reader)
    
    # verify sorting by created_at descending
    timestamps = [row["created_at"] for row in reader]
    assert timestamps == sorted(timestamps, reverse=True)
