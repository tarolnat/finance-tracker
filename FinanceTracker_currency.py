from __future__ import annotations
from typing import TYPE_CHECKING

class Currency:
    def __init__(self, code: str = "PHP", symbol: str = "₱", base_code: str = "PHP") -> None:
        self.code = code.upper()
        self.symbol = symbol
        self.base_code = base_code.upper()

    def convert(self, amount: float, to_currency: Currency) -> float:
        # Simplified: only PHP supported now, return same amount
        if self.code == to_currency.code:
            return amount  # No conversion needed
        # Placeholder for real conversion logic, if extended
        raise NotImplementedError(f"Conversion from {self.code} to {to_currency.code} not implemented.")
