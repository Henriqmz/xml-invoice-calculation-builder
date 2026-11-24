from decimal import Decimal
import xml.etree.ElementTree as ET

from app.calculator import compute_calculation, extract_parameters_from_text
from app.xml_builder import render_calculation_xml


def test_extract_compute_and_render_xml():
    doc = (
        "Ref: FIN-2026-101\n"
        "Centro de Custo: Produto & TI\n"
        "Competência: 2026-11\n"
        "Valor Base: R$ 4.400,00\n"
        "Horas Extras: 10\n"
        "Adicional: 10%\n"
    )
    parsed = extract_parameters_from_text(doc)
    assert parsed.reference_code == "FIN-2026-101"
    assert parsed.base_salary == Decimal("4400.00")

    res = compute_calculation(parsed)
    # 4400 / 220 = 20/h; 10h * 1.5 * 20 = 300.00; 10% bonus = 440.00 -> total 5140.00
    assert res.extra_amount == Decimal("300.00")
    assert res.bonus_amount == Decimal("440.00")
    assert res.grand_total == Decimal("5140.00")

    xml_str = render_calculation_xml(res)
    root = ET.fromstring(xml_str.encode("utf-8"))
    assert root.findtext("Totals/GrandTotal") == "5140.00"
    assert root.findtext("Header/Department") == "Produto & TI"
