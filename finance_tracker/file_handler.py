import json
import csv
import os
import shutil

DATA_FILE = "data/expenses.json"
BACKUP_FOLDER = "data/backup"
EXPORT_FOLDER = "data/exports"

def ensure_directories():
    os.makedirs(BACKUP_FOLDER, exist_ok=True)
    os.makedirs(EXPORT_FOLDER, exist_ok=True)

def save_expenses(expenses):
    ensure_directories()

    data = [expense.to_dict() for expense in expenses]

    with open(DATA_FILE, "w") as file:
        json.dump(data, file, indent=4)

def load_expenses():
    if not os.path.exists(DATA_FILE):
        return []

    try:
        with open(DATA_FILE, "r") as file:
            return json.load(file)

    except Exception:
        return []

def create_backup():
    ensure_directories()

    if os.path.exists(DATA_FILE):
        shutil.copy(
            DATA_FILE,
            f"{BACKUP_FOLDER}/expenses_backup.json"
        )

def export_csv(expenses):
    ensure_directories()

    filename = f"{EXPORT_FOLDER}/expenses.csv"

    with open(filename, "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow([
            "Date",
            "Amount",
            "Category",
            "Description"
        ])

        for exp in expenses:
            writer.writerow([
                exp.date,
                exp.amount,
                exp.category,
                exp.description
            ])

    return filename