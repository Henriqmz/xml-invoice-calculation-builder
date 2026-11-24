from __future__ import annotations

import argparse
from pathlib import Path

from .calculator import compute_calculation, extract_parameters_from_text
from .xml_builder import render_calculation_xml


def main() -> None:
    parser = argparse.ArgumentParser(description="XML Financial Calculation Builder")
    parser.add_argument("--demo", action="store_true", help="Gera um arquivo XML a partir de documento demo")
    args = parser.parse_args()
    if not args.demo:
        print("Use --demo para gerar o cálculo XML de exemplo.")
        return

    sample_doc = """
    Relatório de Fechamento Mensal
    Ref: FIN-2026-884
    Centro de Custo: Engenharia de Dados
    Competência: 2026-11
    Valor Base: R$ 8.800,00
    Horas Extras: 12
    Adicional: 15%
    """
    parsed = extract_parameters_from_text(sample_doc)
    result = compute_calculation(parsed)
    xml_text = render_calculation_xml(result)
    out = Path("output/calculo_demo.xml")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(xml_text, encoding="utf-8")
    print(f"XML gerado em: {out} | Total Geral: R$ {result.grand_total:.2f}")


if __name__ == "__main__":
    main()
