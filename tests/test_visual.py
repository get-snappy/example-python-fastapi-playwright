import os
import uuid
import httpx
from fastapi.testclient import TestClient

from app import app

client = TestClient(app)


def snap(
    html: str,
    name: str,
    *,
    dimensions: list[dict[str, int]] | None = None,
    playwright_options: dict | None = None,
) -> None:
    if os.environ.get("GET_SNAPPY_DISABLED") == "true":
        return

    base_url = os.environ.get("GET_SNAPPY_SERVER_URL", "http://localhost:4050").rstrip("/")
    snap_id = str(uuid.uuid4())
    payload = {
        "name": name,
        "html": html,
        "options": {"name": name, "dimensions": dimensions or [{"width": 1280, "height": 720}]},
        "playwright_options": {"full_page": True, **(playwright_options or {})},
    }
    response = httpx.post(f"{base_url}/snappy-api/snapshot/{snap_id}", json=payload, timeout=10.0)
    response.raise_for_status()


def test_invoices_responsive():
    res = client.get("/")
    assert res.status_code == 200
    assert "INV-1042" in res.text

    snap(
        res.text,
        "Invoices - Responsive",
        dimensions=[
            {"width": 1280, "height": 720},
            {"width": 375, "height": 812},
        ],
    )


def test_invoices_dark_mode():
    res = client.get("/")
    assert res.status_code == 200

    snap(
        res.text,
        "Invoices - Dark Mode",
        playwright_options={"dark_mode": True},
    )


def test_invoices_filtered_overdue():
    res = client.get("/?status=overdue")
    assert res.status_code == 200
    assert "INV-1040" in res.text
    assert "INV-1042" not in res.text

    snap(res.text, "Invoices - Overdue Only")
