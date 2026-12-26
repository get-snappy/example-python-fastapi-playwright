from pathlib import Path
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

BASE_DIR = Path(__file__).resolve().parent

app = FastAPI(title="FastAPI + Get Snappy Example")
app.mount("/assets", StaticFiles(directory=BASE_DIR / "static" / "assets"), name="assets")
templates = Jinja2Templates(directory=BASE_DIR / "templates")

INVOICES = [
    {"id": "INV-1042", "customer": "Acme Corp", "amount": "$2,400.00", "status": "paid"},
    {"id": "INV-1041", "customer": "Northwind", "amount": "$890.00", "status": "pending"},
    {"id": "INV-1040", "customer": "Globex", "amount": "$1,250.00", "status": "overdue"},
]


@app.get("/", response_class=HTMLResponse)
def index(request: Request, status: str = "all"):
    rows = INVOICES if status == "all" else [i for i in INVOICES if i["status"] == status]
    return templates.TemplateResponse(
        request,
        "index.html",
        {"invoices": rows, "status": status},
    )
