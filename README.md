# XML Financial Calculation Builder (Extrator + Motor de Cálculo + XML + Painel)

![Interface XML Calculation Studio](docs/preview.png)

Pipeline em Python + FastAPI para extrair parâmetros estruturados de documentos/planilhas de orçamento, executar cálculos financeiros padronizados (horas extras, adicionais, encargos e totais) e gerar arquivos **XML validados a partir de templates (`xml.etree.ElementTree`)** com painel web interativo para conferência, cópia e download.

## Arquitetura

```mermaid
flowchart LR
    DOC[Documento PDF / Texto] --> EXT[Extractor Engine\nRegex + Schema Validator]
    EXT --> CALC[Calculation Engine\nRegras Financeiras]
    CALC --> XML[XML Template Builder\nXSD/ElementTree]
    XML --> UI[FastAPI Panel\nPreview & Download]
```

## Recursos

- **Extração Estruturada:** identifica competência, valor-base, horas, percentuais de adicional e centro de custo a partir de texto bruto ou PDF.
- **Motor de Cálculo Auditável:** calcula valores com precisão decimal (`Decimal`, `ROUND_HALF_UP`) evitando erros de ponto flutuante.
- **Geração de XML por Template:** preenche um molde XML (`templates/calculation_template.xml`) com memória de cálculo detalhada pronta para importação em sistemas ERP/contábeis.
- **Painel Web + API REST (`FastAPI`):** permite enviar dados, visualizar a memória de cálculo e baixar o XML gerado.

## Como Executar

```bash
pip install -r requirements.txt

# 1. Demonstração via CLI (gera XML a partir de documento fictício)
python -m app.cli --demo

# 2. Painel Web / API em http://127.0.0.1:8010
uvicorn app.main:app --port 8010 --reload

# 3. Testes automatizados
pytest -v
```
