from __future__ import annotations
from typing import Optional
from hashlib import sha256
from models.currency import Currency

class User:
    def __init__(self, id: int, name: str, email: str, password_hash: str, preferred_currency: Currency) -> None:
        self.id = id
        self.name = name
        self.email = email
        self.password_hash = password_hash
        self.preferred_currency = preferred_currency
        self.accounts = []

    @staticmethod
    def hash_password(password: str) -> str:
        return sha256(password.encode('utf-8')).hexdigest()

    @classmethod
    def register(cls, id: int, name: str, email: str, password: str, preferred_currency: Currency) -> User:
        password_hash = cls.hash_password(password)
        return cls(id, name, email, password_hash, preferred_currency)

    def login(self, password: str) -> bool:
        return self.password_hash == self.hash_password(password)

    def update_profile(self, name: Optional[str] = None, email: Optional[str] = None, preferred_currency: Optional[Currency] = None) -> None:
        if name:
            self.name = name
        if email:
            self.email = email
        if preferred_currency:
            self.preferred_currency = preferred_currency

    def add_account(self, account: Account) -> None:
        self.accounts.append(account)
