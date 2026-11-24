from __future__ import annotations

import re
from dataclasses import dataclass
from decimal import Decimal, ROUND_HALF_UP


@dataclass(frozen=True)
class CalculationInput:
    reference_code: str
    department: str
    period: str
    base_salary: Decimal
    extra_hours: Decimal
    bonus_percent: Decimal


@dataclass(frozen=True)
class CalculationResult:
    input_data: CalculationInput
    base_amount: Decimal
    extra_amount: Decimal
    bonus_amount: Decimal
    grand_total: Decimal


def _q(val: Decimal) -> Decimal:
    return val.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def extract_parameters_from_text(raw_text: str) -> CalculationInput:
    """Extracts structured calculation parameters from unstructured document text."""
    ref_m = re.search(r"Ref(?:erência)?:\s*([A-Z0-9-]+)", raw_text, re.IGNORECASE)
    dept_m = re.search(r"Centro de Custo:\s*([^\n\r]+)", raw_text, re.IGNORECASE)
    period_m = re.search(r"Competência:\s*(\d{4}-\d{2})", raw_text, re.IGNORECASE)
    base_m = re.search(r"Valor Base:\s*R?\$?\s*([\d.,]+)", raw_text, re.IGNORECASE)
    hours_m = re.search(r"Horas Extras:\s*([\d.,]+)", raw_text, re.IGNORECASE)
    bonus_m = re.search(r"Adicional:\s*([\d.,]+)\s*%", raw_text, re.IGNORECASE)

    def parse_dec(match: re.Match[str] | None, default: str) -> Decimal:
        if not match:
            return Decimal(default)
        raw = match.group(1).strip()
        if "," in raw and "." in raw:
            raw = raw.replace(".", "").replace(",", ".")
        elif "," in raw:
            raw = raw.replace(",", ".")
        return Decimal(raw)

    return CalculationInput(
        reference_code=ref_m.group(1).strip() if ref_m else "CALC-0001",
        department=dept_m.group(1).strip() if dept_m else "Operações",
        period=period_m.group(1).strip() if period_m else "2026-11",
        base_salary=parse_dec(base_m, "0.00"),
        extra_hours=parse_dec(hours_m, "0"),
        bonus_percent=parse_dec(bonus_m, "0"),
    )


def compute_calculation(data: CalculationInput, monthly_divisor: Decimal = Decimal("220")) -> CalculationResult:
    """Computes exact financial totals using Decimal arithmetic (50% overtime premium)."""
    hourly_rate = data.base_salary / monthly_divisor
    extra_amount = _q(hourly_rate * Decimal("1.5") * data.extra_hours)
    bonus_amount = _q(data.base_salary * (data.bonus_percent / Decimal("100")))
    base_amount = _q(data.base_salary)
    grand_total = _q(base_amount + extra_amount + bonus_amount)
    return CalculationResult(
        input_data=data,
        base_amount=base_amount,
        extra_amount=extra_amount,
        bonus_amount=bonus_amount,
        grand_total=grand_total,
    )
