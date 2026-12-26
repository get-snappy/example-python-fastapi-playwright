# Python FastAPI + pytest + Get Snappy Example (Raw HTTP)

Demonstrates visual regression testing of a Python **FastAPI** + Jinja2 application using `pytest` and Get Snappy's raw HTTP wire contract (`POST http://localhost:4050/snappy-api/snapshot/:id`) — zero Python SDK required.

## Highlights

- Pure Python `snap()` helper (~20 lines using `httpx`) posting server-rendered HTML from FastAPI's `TestClient`
- Sub-second pytest run with no browser launched inside Python tests
- Responsive viewports (`1280x720`, `375x812`), dark mode, and filtered query state

## Run Locally (No API Key Required)

```bash
uv sync
npm install
npx get-snappy install-browsers
npm run snappy:dry-run
```
