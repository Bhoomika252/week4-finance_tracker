from finance_tracker.expense import Expense

class ExpenseManager:
    def __init__(self):
        self.expenses = []

    def add_expense(self, expense):
        self.expenses.append(expense)

    def remove_expense(self, index):
        if 0 <= index < len(self.expenses):
            del self.expenses[index]

    def get_all_expenses(self):
        return self.expenses

    def search_expenses(self, keyword):
        result = []

        for expense in self.expenses:
            if keyword.lower() in expense.description.lower():
                result.append(expense)

        return result

    def category_breakdown(self):
        breakdown = {}

        for expense in self.expenses:
            breakdown[expense.category] = (
                breakdown.get(expense.category, 0)
                + expense.amount
            )

        return breakdown