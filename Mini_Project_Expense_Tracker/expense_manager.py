
import csv
import os
from datetime import datetime

CSV_FILE = "expenses.csv"
LOG_FILE = "activity.txt"

FIELDS = ["ID", "Date", "Name", "Category", "Amount"]


def log_activity(message):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(LOG_FILE, "a") as file:
        file.write(f"[{timestamp}] {message}\n")


def read_expenses():

    if not os.path.exists(CSV_FILE):
        return []

    try:
        with open(CSV_FILE, "r", newline="") as file:
            reader = csv.DictReader(file)
            return list(reader)

    except FileNotFoundError:
        return []


def save_expenses(expenses):

    with open(CSV_FILE, "w", newline="") as file:

        writer = csv.DictWriter(file, fieldnames=FIELDS)

        writer.writeheader()
        writer.writerows(expenses)


def add_expense(name, category, amount, date):

    name = name.strip()
    category = category.strip()

    if not name or not category:
        raise ValueError("Expense name and category are required.")

    try:
        amount = float(amount)
    except (ValueError, TypeError):
        raise ValueError("Amount must be a valid number.")

    if amount <= 0:
        raise ValueError("Amount must be greater than zero.")

    expenses = read_expenses()

    expense_id = max(
        [int(item["ID"]) for item in expenses],
        default=0
    ) + 1

    expense = {
        "ID": str(expense_id),
        "Date": date,
        "Name": name,
        "Category": category,
        "Amount": f"{amount:.2f}"
    }

    expenses.append(expense)

    save_expenses(expenses)

    log_activity(f"Added expense: {name}")

    return expense


def search_expenses(keyword):

    expenses = read_expenses()

    keyword = keyword.strip().lower()

    return [
        expense for expense in expenses
        if keyword in expense["Name"].lower()
        or keyword in expense["Category"].lower()
    ]


def delete_expense(expense_id):

    expenses = read_expenses()

    updated_expenses = [
        expense for expense in expenses
        if expense["ID"] != str(expense_id)
    ]

    if len(updated_expenses) == len(expenses):
        raise ValueError("Expense ID not found.")

    save_expenses(updated_expenses)

    log_activity(f"Deleted expense ID: {expense_id}")

    return "Expense deleted successfully."


def calculate_total():

    expenses = read_expenses()

    return sum(float(item["Amount"]) for item in expenses)
