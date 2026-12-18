
import json
import os

# File used to store expenses
DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "expenses.json")

# List to store expenses
expenses = []


# Load existing expenses when the program starts
def load_expenses():
    global expenses

    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as file:
            expenses = json.load(file)
    else:
        expenses = []


# Save expenses to JSON file
def save_expenses():
    with open(DATA_FILE, "w") as file:
        json.dump(expenses, file, indent=4)


# Generate the next expense ID
def generate_expense_id():
    if not expenses:
        return 1

    return max(expense["expense_id"] for expense in expenses) + 1


# 1. Add an expense
def add_expense(category: str, amount: float, description: str):

    # Input validation
    if not category.strip():
        return "Error: Category cannot be empty."

    if not isinstance(amount, (int, float)) or isinstance(amount, bool):
        return "Error: Amount must be a number."

    if amount <= 0:
        return "Error: Amount must be greater than zero."

    if not description.strip():
        return "Error: Description cannot be empty."

    expense = {
        "expense_id": generate_expense_id(),
        "category": category.strip().title(),
        "amount": round(float(amount), 2),
        "description": description.strip()
    }

    expenses.append(expense)
    save_expenses()

    return f"Expense added successfully: {expense}"


# 2. View all expenses
def view_expenses():

    if not expenses:
        return "No expenses found."

    return expenses


# 3. Search expenses by category
def search_by_category(category: str):

    if not category.strip():
        return "Error: Category cannot be empty."

    results = [
        expense for expense in expenses
        if expense["category"].lower() == category.strip().lower()
    ]

    if not results:
        return f"No expenses found in category: {category}"

    return results


# 4. Calculate total expenses
def calculate_total(category: str = ""):

    if category and not category.strip():
        return "Error: Category cannot be empty."

    if category:
        selected_expenses = search_by_category(category)

        if isinstance(selected_expenses, str):
            return selected_expenses

        total = sum(expense["amount"] for expense in selected_expenses)

        return f"Total {category.strip().title()} expenses: ₹{total:.2f}"

    total = sum(expense["amount"] for expense in expenses)

    return f"Total expenses: ₹{total:.2f}"


# 5. Find the highest expense
def highest_expense():

    if not expenses:
        return "No expenses available."

    highest = max(expenses, key=lambda expense: expense["amount"])

    return highest


# 6. Delete an expense
def delete_expense(expense_id: int):

    if not isinstance(expense_id, int) or isinstance(expense_id, bool):
        return "Error: Expense ID must be an integer."

    for expense in expenses:

        if expense["expense_id"] == expense_id:

            expenses.remove(expense)
            save_expenses()

            return f"Expense ID {expense_id} deleted successfully."

    return f"Expense ID {expense_id} not found."


# 7. Category-wise spending summary
def category_summary():

    if not expenses:
        return "No expenses available."

    summary = {}

    for expense in expenses:

        category = expense["category"]

        if category not in summary:
            summary[category] = 0

        summary[category] += expense["amount"]

    return summary


# Load existing data
load_expenses()
