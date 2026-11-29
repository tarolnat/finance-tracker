from __future__ import annotations
from datetime import date
from typing import Optional

class Transaction:
    def __init__(self, id: int, account_id: int, date: date, amount: float, type: str,
                 category_id: int, merchant_id: Optional[int], description: str, status: str):
        self.id = id
        self.account_id = account_id
        self.date = date
        self.amount = amount
        self.type = type.upper()  # INCOME or EXPENSE
        self.category_id = category_id
        self.merchant_id = merchant_id
        self.description = description
        self.status = status

    def categorize(self, category_id: int) -> None:
        self.category_id = category_id

    def update_status(self, status: str) -> None:
        self.status = status.upper()
