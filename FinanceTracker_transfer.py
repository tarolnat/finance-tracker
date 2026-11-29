from __future__ import annotations
from datetime import date
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from models.account import Account

class Transfer:
    def __init__(self, id: int, source_account: Account, destination_account: Account, amount: float, date: date, details: str):
        self.id = id
        self.source_account = source_account
        self.destination_account = destination_account
        self.amount = amount
        self.date = date
        self.details = details
        self.executed = False

    def execute(self) -> None:
        if self.executed:
            raise RuntimeError("Transfer already executed")
        self.source_account.withdraw(self.amount)
        self.destination_account.deposit(self.amount)
        self.executed = True

    def reverse(self) -> None:
        if not self.executed:
            raise RuntimeError("Transfer not executed yet")
        self.destination_account.withdraw(self.amount)
        self.source_account.deposit(self.amount)
        self.executed = False
