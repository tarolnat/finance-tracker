from datetime import date

class SavingsGoal:
    def __init__(self, id: int, user_id: int, name: str, target_amount: float, current_amount: float, deadline: date):
        self.id = id
        self.user_id = user_id
        self.name = name
        self.target_amount = target_amount
        self.current_amount = current_amount
        self.deadline = deadline

    def add_contribution(self, amount: float) -> None:
        if amount < 0:
            raise ValueError("Contribution amount must be non-negative")
        self.current_amount += amount

    def get_progress(self) -> float:
        if self.target_amount == 0:
            return 0.0
        return min(self.current_amount / self.target_amount, 1.0)
