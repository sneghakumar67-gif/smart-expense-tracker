import json
from expense import Expense

class ExpenseManager:
    def __init__(self, filename="data.json"):
        self.filename = filename
        self.expenses = self.load_expenses()

    def load_expenses(self):
        try:
            with open(self.filename, "r") as file:
                return json.load(file)
        except FileNotFoundError:
            return []

    def save_expenses(self):
        with open(self.filename, "w") as file:
            json.dump(self.expenses, file, indent=4)

    def add_expense(self, expense: Expense):
        self.expenses.append(expense.to_dict())
        self.save_expenses()

    def get_total_expense(self):
        return sum(e["amount"] for e in self.expenses)
