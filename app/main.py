from __future__ import annotations

from typing import Any

from fastapi import FastAPI
from fastapi.responses import HTMLResponse, Response
from pydantic import BaseModel

from .calculator import compute_calculation, extract_parameters_from_text
from .xml_builder import render_calculation_xml

app = FastAPI(title="XML Financial Calculation Builder", version="2.0.0")


class TextDocumentPayload(BaseModel):
    document_text: str


STUDIO_HTML = """<!doctype html>
<html lang="pt-BR" data-theme="dark">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>XML Financial Calculation Studio</title>
  <link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;600&family=Plus+Jakarta+Sans:wght@400;600;700;800&display=swap" rel="stylesheet" />
  <style>
    :root, [data-theme="dark"] {
      --bg: #050a0f;
      --surface: #0b1219;
      --surface-2: #111b24;
      --surface-hover: #172430;
      --text: #f0f7fc;
      --muted: #9ab3c8;
      --accent: #d4f1ff;
      --accent-ink: #050a0f;
      --accent-soft: rgba(212, 241, 255, 0.11);
      --accent-border: rgba(212, 241, 255, 0.34);
      --border: rgba(212, 241, 255, 0.14);
      --code-bg: #03070b;
    }
    [data-theme="light"] {
      --bg: #f0f7fc;
      --surface: #ffffff;
      --surface-2: #e3eef6;
      --surface-hover: #d5e5f1;
      --text: #050a0f;
      --muted: #395064;
      --accent: #050a0f;
      --accent-ink: #f0f7fc;
      --accent-soft: rgba(5, 10, 15, 0.08);
      --accent-border: rgba(5, 10, 15, 0.3);
      --border: rgba(5, 10, 15, 0.14);
      --code-bg: #f7fbff;
    }
    * { box-sizing: border-box; }
    body {
      margin: 0;
      font-family: "Plus Jakarta Sans", -apple-system, BlinkMacSystemFont, sans-serif;
      background: var(--bg);
      color: var(--text);
      min-height: 100vh;
      transition: background-color 0.25s ease, color 0.25s ease;
    }
    .shell-header {
      padding: 18px max(24px, calc((100% - 1180px) / 2));
      border-bottom: 1px solid var(--border);
      background: var(--surface);
      display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 1rem;
    }
    .brand { display: flex; align-items: center; gap: 0.85rem; }
    .logo-mark {
      width: 38px; height: 38px; border-radius: 10px;
      background: var(--accent); color: var(--accent-ink);
      display: grid; place-items: center; font-weight: 900; font-size: 0.86rem;
    }
    .brand-title { font-weight: 800; font-size: 1.08rem; }
    .brand-sub { font-size: 0.78rem; color: var(--muted); }
    .btn {
      display: inline-flex; align-items: center; justify-content: center; gap: 0.45rem;
      padding: 0.54rem 0.95rem; border-radius: 9px; border: 1px solid var(--border);
      background: var(--surface-2); color: var(--text); font: inherit; font-size: 0.82rem;
      font-weight: 700; cursor: pointer; text-decoration: none;
    }
    .btn:hover { background: var(--surface-hover); border-color: var(--accent-border); }
    .btn-primary { background: var(--accent); color: var(--accent-ink); border-color: var(--accent); }
    .btn-sm { padding: 0.36rem 0.7rem; font-size: 0.76rem; border-radius: 7px; }

    .shell-body {
      width: min(1180px, calc(100% - 48px));
      margin: 0 auto;
      padding: 26px 0 44px;
    }
    .kpi-grid {
      display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 0.9rem; margin-bottom: 22px;
    }
    .kpi {
      background: var(--surface-2); border: 1px solid var(--border); border-left: 4px solid var(--accent);
      border-radius: 12px; padding: 0.95rem 1.1rem;
    }
    .kpi-label { font-size: 0.72rem; color: var(--muted); font-weight: 700; text-transform: uppercase; letter-spacing: 0.06em; }
    .kpi-val { font-size: 1.55rem; font-weight: 800; color: var(--accent); margin-top: 0.2rem; font-family: "JetBrains Mono", monospace; }

    .studio-grid {
      display: grid; grid-template-columns: 0.95fr 1.15fr; gap: 20px; align-items: start;
    }
    .card {
      background: var(--surface-2); border: 1px solid var(--border); border-radius: 14px; padding: 1.25rem;
    }
    .card h2 { margin: 0 0 0.35rem; font-size: 1.04rem; }
    .sub { margin: 0 0 0.9rem; font-size: 0.82rem; color: var(--muted); }
    .presets { display: flex; flex-wrap: wrap; gap: 0.45rem; margin-bottom: 0.8rem; }
    textarea {
      width: 100%; min-height: 215px; padding: 0.85rem; border-radius: 10px;
      border: 1px solid var(--border); background: var(--code-bg); color: var(--text);
      font-family: "JetBrains Mono", monospace; font-size: 0.83rem; line-height: 1.55; resize: vertical;
    }
    pre {
      margin: 0; padding: 1rem; border-radius: 10px; border: 1px solid var(--border);
      background: var(--code-bg); color: var(--text); font-family: "JetBrains Mono", monospace;
      font-size: 0.8rem; line-height: 1.5; overflow-x: auto; max-height: 360px;
    }
    .meta-bar {
      display: flex; flex-wrap: wrap; gap: 0.5rem; margin-bottom: 0.85rem;
    }
    .pill {
      font-family: "JetBrains Mono", monospace; font-size: 0.74rem; padding: 0.24rem 0.6rem;
      border-radius: 999px; background: var(--accent-soft); border: 1px solid var(--accent-border); color: var(--accent);
    }
    @media (max-width: 920px) {
      .kpi-grid { grid-template-columns: repeat(2, 1fr); }
      .studio-grid { grid-template-columns: 1fr; }
    }
  </style>
</head>
<body>
  <header class="shell-header">
    <div class="brand">
      <span class="logo-mark">XML</span>
      <div>
        <div class="brand-title">XML Financial Calculation Builder</div>
        <div class="brand-sub">Extrator Regex · Aritmética Exata Decimal (ROUND_HALF_UP) · Validação ElementTree</div>
      </div>
    </div>
    <div style="display:flex;gap:0.55rem;align-items:center">
      <a href="/docs" target="_blank" class="btn">API /docs</a>
      <button id="themeToggle" class="btn" type="button" style="border-radius:999px">
        <span id="themeIcon">☀</span> <span id="themeLabel">Modo Claro</span>
      </button>
    </div>
  </header>

  <main class="shell-body">
    <section class="kpi-grid">
      <div class="kpi"><div class="kpi-label">Valor Base</div><div class="kpi-val" id="kBase">R$ --</div></div>
      <div class="kpi"><div class="kpi-label">Horas Extras (+50%)</div><div class="kpi-val" id="kExtra">R$ --</div></div>
      <div class="kpi"><div class="kpi-label">Adicional</div><div class="kpi-val" id="kBonus">R$ --</div></div>
      <div class="kpi"><div class="kpi-label">Total Líquido XML</div><div class="kpi-val" id="kTotal">R$ --</div></div>
    </section>

    <div class="studio-grid">
      <section class="card">
        <h2>1 · Texto Bruto do Documento / Espelho</h2>
        <p class="sub">Cole o texto extraído de um PDF/e-mail ou selecione um dos cenários sintéticos abaixo.</p>
        <div class="presets">
          <button type="button" class="btn btn-sm" onclick="loadPreset(0)">Cenário 1: Produto &amp; TI</button>
          <button type="button" class="btn btn-sm" onclick="loadPreset(1)">Cenário 2: Operações Logísticas</button>
          <button type="button" class="btn btn-sm" onclick="loadPreset(2)">Cenário 3: Engenharia Cloud</button>
        </div>
        <textarea id="docInput"></textarea>
        <button id="calcBtn" type="button" class="btn btn-primary" style="width:100%;margin-top:0.8rem">
          Processar Memória de Cálculo &amp; Gerar XML
        </button>
      </section>

      <section class="card">
        <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:0.5rem;margin-bottom:0.5rem">
          <h2 style="margin:0">2 · XML Validado Pronto para ERP</h2>
          <div style="display:flex;gap:0.45rem">
            <button id="copyXmlBtn" type="button" class="btn btn-sm">Copiar XML</button>
            <button id="downloadXmlBtn" type="button" class="btn btn-sm btn-primary">Baixar .xml</button>
          </div>
        </div>
        <p class="sub">Validado sintaticamente via <code>xml.etree.ElementTree.fromstring</code> antes da entrega.</p>
        <div id="metaBar" class="meta-bar"></div>
        <pre id="xmlOutput"></pre>
      </section>
    </div>
  </main>

  <script>
    const PRESETS = [
      "Ref: FIN-2026-101\\nCentro de Custo: Produto & TI\\nCompetência: 2026-11\\nValor Base: R$ 6.600,00\\nHoras Extras: 12\\nAdicional: 15%",
      "Ref: LOG-2026-408\\nCentro de Custo: Operações & Frota\\nCompetência: 2026-11\\nValor Base: R$ 4.180,00\\nHoras Extras: 18,5\\nAdicional: 10%",
      "Ref: SRE-2026-912\\nCentro de Custo: Engenharia de Plataforma\\nCompetência: 2026-12\\nValor Base: R$ 9.240,00\\nHoras Extras: 8\\nAdicional: 20%"
    ];

    const root = document.documentElement;
    function applyTheme(t) {
      root.setAttribute("data-theme", t);
      localStorage.setItem("xml-theme", t);
      document.getElementById("themeIcon").textContent = t === "light" ? "☾" : "☀";
      document.getElementById("themeLabel").textContent = t === "light" ? "Modo Escuro" : "Modo Claro";
    }
    applyTheme(localStorage.getItem("xml-theme") || "dark");
    document.getElementById("themeToggle").addEventListener("click", () => {
      applyTheme(root.getAttribute("data-theme") === "dark" ? "light" : "dark");
    });

    let lastXml = "";
    let lastRef = "calculo";

    function brl(v) {
      return "R$ " + Number(v).toLocaleString("pt-BR", { minimumFractionDigits: 2, maximumFractionDigits: 2 });
    }

    async function runCalculation() {
      const text = document.getElementById("docInput").value;
      const resp = await fetch("/api/calculate/preview", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ document_text: text }),
      });
      const data = await resp.json();
      lastXml = data.xml;
      lastRef = data.reference_code;
      document.getElementById("kBase").textContent = brl(data.base_amount);
      document.getElementById("kExtra").textContent = brl(data.extra_amount);
      document.getElementById("kBonus").textContent = brl(data.bonus_amount);
      document.getElementById("kTotal").textContent = brl(data.grand_total);
      document.getElementById("metaBar").innerHTML = `
        <span class="pill">Ref: ${data.reference_code}</span>
        <span class="pill">${data.department}</span>
        <span class="pill">Competência: ${data.period}</span>
        <span class="pill">HE: ${data.extra_hours}h · Adic.: ${data.bonus_percent}%</span>
      `;
      document.getElementById("xmlOutput").textContent = data.xml;
    }

    function loadPreset(idx) {
      document.getElementById("docInput").value = PRESETS[idx];
      runCalculation();
    }

    document.getElementById("calcBtn").addEventListener("click", runCalculation);
    document.getElementById("copyXmlBtn").addEventListener("click", async () => {
      await navigator.clipboard.writeText(lastXml);
      const btn = document.getElementById("copyXmlBtn");
      btn.textContent = "Copiado!";
      setTimeout(() => { btn.textContent = "Copiar XML"; }, 1800);
    });
    document.getElementById("downloadXmlBtn").addEventListener("click", () => {
      const blob = new Blob([lastXml], { type: "application/xml" });
      const a = document.createElement("a");
      a.href = URL.createObjectURL(blob);
      a.download = `${lastRef.toLowerCase()}.xml`;
      a.click();
    });

    loadPreset(0);
  </script>
</body>
</html>
"""


@app.get("/", response_class=HTMLResponse)
def home() -> str:
    return STUDIO_HTML


@app.post("/api/calculate/preview")
def preview_calculation_endpoint(payload: TextDocumentPayload) -> dict[str, Any]:
    parsed = extract_parameters_from_text(payload.document_text)
    result = compute_calculation(parsed)
    xml_body = render_calculation_xml(result)
    return {
        "reference_code": parsed.reference_code,
        "department": parsed.department,
        "period": parsed.period,
        "extra_hours": str(parsed.extra_hours),
        "bonus_percent": str(parsed.bonus_percent),
        "base_amount": f"{result.base_amount:.2f}",
        "extra_amount": f"{result.extra_amount:.2f}",
        "bonus_amount": f"{result.bonus_amount:.2f}",
        "grand_total": f"{result.grand_total:.2f}",
        "xml": xml_body,
    }


@app.post("/api/calculate/xml")
def generate_xml_endpoint(payload: TextDocumentPayload) -> Response:
    parsed = extract_parameters_from_text(payload.document_text)
    result = compute_calculation(parsed)
    xml_body = render_calculation_xml(result)
    return Response(content=xml_body, media_type="application/xml")
