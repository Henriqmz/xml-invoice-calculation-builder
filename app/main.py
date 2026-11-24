from __future__ import annotations

from fastapi import FastAPI
from fastapi.responses import HTMLResponse, Response
from pydantic import BaseModel

from .calculator import compute_calculation, extract_parameters_from_text
from .xml_builder import render_calculation_xml

app = FastAPI(title="XML Financial Calculation Builder", version="1.0.0")


class TextDocumentPayload(BaseModel):
    document_text: str


@app.get("/", response_class=HTMLResponse)
def home() -> str:
    return (
        "<html><body style='font-family:system-ui;padding:2rem;background:#0f172a;color:#e2e8f0'>"
        "<h1>XML Financial Calculation Builder</h1>"
        "<p>Envie texto estruturado para <code>POST /api/calculate/xml</code> ou explore <code>/docs</code>.</p>"
        "</body></html>"
    )


@app.post("/api/calculate/xml")
def generate_xml_endpoint(payload: TextDocumentPayload) -> Response:
    parsed = extract_parameters_from_text(payload.document_text)
    result = compute_calculation(parsed)
    xml_body = render_calculation_xml(result)
    return Response(content=xml_body, media_type="application/xml")
