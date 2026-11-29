from __future__ import annotations
from models.currency import Currency

class Account:
    def __init__(self, id: int, user_id: int, name: str, type: str, balance: float, currency: Currency):
        self.id = id
        self.user_id = user_id
        self.name = name
        self.type = type
        self.balance = balance
        self.currency = currency

    def deposit(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self.balance += amount

    def withdraw(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if amount > self.balance:
            raise ValueError("Insufficient funds")
        self.balance -= amount

    def get_balance(self) -> float:
        return self.balance
