from categories import CATEGORIES
from storage import get_next_id

def get_expense_data():
    expense_id = get_next_id()
    description = input("Enter expense description: ").strip().lower()
    print("\nAvailable categories:", ", ".join(CATEGORIES))
    category = input("Enter expense category: ").strip().lower()
    amount = float(input("Enter expense amount: "))
    day = int(input("Enter expense day (DD): "))
    month = int(input("Enter expense month (MM): "))
    year = int(input("Enter expense year (YYYY): "))
    date = f"{year}-{month:02d}-{day:02d}"
    return expense_id, description, category, amount, date


def get_description_to_delete():
    return input("Enter the description of the expense to delete: ").strip().lower()