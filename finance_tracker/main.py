from finance_tracker.expense import Expense
from finance_tracker.expense_manager import ExpenseManager
from finance_tracker.file_handler import (
    save_expenses,
    load_expenses,
    export_csv,
    create_backup
)
from finance_tracker.reports import (
    monthly_report,
    category_report,
    statistics
)
from finance_tracker.utils import (
    validate_amount,
    validate_date,
    CATEGORIES
)

class FinanceTracker:

    def __init__(self):
        self.manager = ExpenseManager()

        data = load_expenses()

        for item in data:
            self.manager.add_expense(
                Expense.from_dict(item)
            )

    def add_expense(self):
        print("\nADD EXPENSE")

        date = input("Date (YYYY-MM-DD): ")

        if not validate_date(date):
            print("Invalid date.")
            return

        amount = input("Amount: ")

        if not validate_amount(amount):
            print("Invalid amount.")
            return

        print("\nCategories")

        for i, cat in enumerate(CATEGORIES, 1):
            print(i, cat)

        choice = int(input("Choose category: "))

        category = CATEGORIES[choice - 1]

        description = input("Description: ")

        expense = Expense(
            date,
            amount,
            category,
            description
        )

        self.manager.add_expense(expense)

        save_expenses(
            self.manager.get_all_expenses()
        )

        print("Expense Added.")

    def view_expenses(self):
        print("\nALL EXPENSES")

        expenses = self.manager.get_all_expenses()

        if not expenses:
            print("No expenses found.")
            return

        for i, expense in enumerate(expenses, 1):
            print(i, expense)

    def search_expenses(self):
        keyword = input("Enter keyword: ")

        result = self.manager.search_expenses(
            keyword
        )

        for exp in result:
            print(exp)

    def monthly_report(self):
        monthly_report(
            self.manager.get_all_expenses()
        )

    def category_breakdown(self):
        category_report(
            self.manager.get_all_expenses()
        )

    def statistics(self):
        statistics(
            self.manager.get_all_expenses()
        )

    def export_data(self):
        path = export_csv(
            self.manager.get_all_expenses()
        )

        print("Exported:", path)

    def backup(self):
        create_backup()
        print("Backup Created.")

    def run(self):

        while True:

            print("\n")
            print("=" * 50)
            print("PERSONAL FINANCE TRACKER")
            print("=" * 50)

            print("1. Add Expense")
            print("2. View Expenses")
            print("3. Search Expense")
            print("4. Monthly Report")
            print("5. Category Breakdown")
            print("6. Statistics")
            print("7. Export CSV")
            print("8. Backup Data")
            print("0. Exit")

            choice = input("Choice: ")

            if choice == "1":
                self.add_expense()

            elif choice == "2":
                self.view_expenses()

            elif choice == "3":
                self.search_expenses()

            elif choice == "4":
                self.monthly_report()

            elif choice == "5":
                self.category_breakdown()

            elif choice == "6":
                self.statistics()

            elif choice == "7":
                self.export_data()

            elif choice == "8":
                self.backup()

            elif choice == "0":
                print("Goodbye!")
                break

            else:
                print("Invalid choice.")