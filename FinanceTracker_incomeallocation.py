from __future__ import annotations

class IncomeAllocation:
    def __init__(self, id: int, transaction_id: int,
                 savings_amount: float, needs_amount: float, wants_amount: float,
                 confirmed: bool = False):
        self.id = id
        self.transaction_id = transaction_id
        self.savings_amount = savings_amount
        self.needs_amount = needs_amount
        self.wants_amount = wants_amount
        self.confirmed = confirmed

    def propose(self):
        # Just a placeholder for any logic needed
        pass

    def confirm(self):
        self.confirmed = True
