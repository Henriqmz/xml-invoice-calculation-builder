from __future__ import annotations

import xml.etree.ElementTree as ET
from pathlib import Path
from xml.sax.saxutils import escape

from .calculator import CalculationResult

DEFAULT_TEMPLATE = Path(__file__).resolve().parent.parent / "templates" / "calculation_template.xml"


def render_calculation_xml(result: CalculationResult, template_path: Path = DEFAULT_TEMPLATE) -> str:
    """Renders and XML-validates a calculation payload from the XML template."""
    raw_tpl = template_path.read_text(encoding="utf-8")
    replacements = {
        "{{REFERENCE_CODE}}": escape(result.input_data.reference_code),
        "{{DEPARTMENT}}": escape(result.input_data.department),
        "{{PERIOD}}": escape(result.input_data.period),
        "{{BASE_RATE}}": str(result.input_data.base_salary),
        "{{EXTRA_HOURS}}": str(result.input_data.extra_hours),
        "{{BONUS_PERCENT}}": str(result.input_data.bonus_percent),
        "{{BASE_AMOUNT}}": f"{result.base_amount:.2f}",
        "{{EXTRA_AMOUNT}}": f"{result.extra_amount:.2f}",
        "{{BONUS_AMOUNT}}": f"{result.bonus_amount:.2f}",
        "{{GRAND_TOTAL}}": f"{result.grand_total:.2f}",
    }
    rendered = raw_tpl
    for placeholder, value in replacements.items():
        rendered = rendered.replace(placeholder, value)

    # Parse back to guarantee well-formed XML
    ET.fromstring(rendered.encode("utf-8"))
    return rendered
