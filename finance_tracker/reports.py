from collections import defaultdict

def monthly_report(expenses):
    total = sum(exp.amount for exp in expenses)

    print("\n===== MONTHLY REPORT =====")
    print(f"Total Expenses: ₹{total:.2f}")

def category_report(expenses):
    categories = defaultdict(float)

    for exp in expenses:
        categories[exp.category] += exp.amount

    print("\n===== CATEGORY REPORT =====")

    for category, amount in categories.items():
        print(f"{category}: ₹{amount:.2f}")

def statistics(expenses):
    if not expenses:
        print("No expenses available.")
        return

    total = sum(exp.amount for exp in expenses)

    average = total / len(expenses)

    highest = max(expenses, key=lambda x: x.amount)

    print("\n===== STATISTICS =====")
    print(f"Total: ₹{total:.2f}")
    print(f"Average: ₹{average:.2f}")
    print(f"Highest Expense: ₹{highest.amount:.2f}")