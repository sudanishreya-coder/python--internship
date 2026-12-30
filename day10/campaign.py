class Campaign:
    def __init__(self, name, platform, budget, spend, revenue):
        self.name = name
        self.platform = platform
        self.budget = budget
        self.spend = spend
        self.revenue = revenue

    def remaining_budget(self):
        return self.budget - self.spend

    def roi(self):
        if self.spend == 0:
            return 0
        return ((self.revenue - self.spend) / self.spend) * 100

    def is_over_budget(self):
        return self.spend > self.budget

    def __str__(self):
        return (
            f"Campaign Name: {self.name}\n"
            f"Platform: {self.platform}\n"
            f"Budget: {self.budget}\n"
            f"Spend: {self.spend}\n"
            f"Revenue: {self.revenue}\n"
            f"Remaining Budget: {self.remaining_budget()}\n"
            f"ROI: {self.roi():.2f}%\n"
            f"Over Budget: {self.is_over_budget()}"
        )
