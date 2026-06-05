from datetime import datetime

CATEGORIES = [
    "Food",
    "Transport",
    "Entertainment",
    "Bills",
    "Shopping",
    "Health",
    "Other"
]

def validate_amount(amount):
    try:
        amount = float(amount)

        if amount <= 0:
            return False

        return True

    except ValueError:
        return False

def validate_date(date_text):
    try:
        datetime.strptime(date_text, "%Y-%m-%d")
        return True

    except ValueError:
        return False