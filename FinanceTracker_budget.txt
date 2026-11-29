class Budget:
    def __init__(self, id: int, user_id: int, category_id: int, month: int, year: int, limit_amount: float, current_spending: float = 0.0):
        self.id = id
        self.user_id = user_id
        self.category_id = category_id
        self.month = month
        self.year = year
        self.limit_amount = limit_amount
        self.current_spending = current_spending

    def check_limit(self) -> bool:
        # Returns True if limit exceeded
        return self.current_spending >= self.limit_amount

    def reset_cycle(self) -> None:
        self.current_spending = 0.0
