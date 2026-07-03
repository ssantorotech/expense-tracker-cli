import storage
import pandas as pd

from models import Expense
from categories import CATEGORIES

# CHECK/VALIDATE
def validate_category(category: str):
    if category not in CATEGORIES:
        raise ValueError(f"Invalid category: {category}. Available categories are: {CATEGORIES}")

# METHODS TO ADD EXPENSES
def add_expense(expense: Expense):
    validate_category(expense.category)
    expense_data = pd.DataFrame({
        'id_expense': [expense.id_expense],
        'description': [expense.description],
        'category': [expense.category],
        'amount': [expense.amount],
        'date': [expense.date],
    })
    storage.save_expense(expense_data)
    

def show_expenses():
    expenses = storage.load_expenses()
    if expenses.empty:
        print("No expenses found.")
        return

    print(expenses)

def filter_expenses_by_month():
    searched_month = input("Enter the month to filter expenses (MM): ")
    expenses = storage.load_expenses()

    expenses['date'] = pd.to_datetime(expenses['date'], format='%Y-%m-%d')
    filtered = expenses[expenses['date'].dt.month == pd.to_datetime(searched_month, format='%m').month]
    print(filtered)


def filter_expenses_by_id():
    expense_id = int(input("Enter the ID of the expense to filter: "))
    expenses = storage.load_expenses()
    filtered = expenses[expenses['id_expense'] == expense_id]
    print(filtered)

def filter_expenses_by_category():
    category = input("Enter the category to filter expenses: ")
    expenses = storage.load_expenses()
    filtered = expenses[expenses['category'] == category]
    print(filtered)

def delete_expense(description: str):
    expenses = storage.load_expenses()
    if expenses.empty:
        print("No expenses found.")
        return

    expenses = expenses[
        expenses["description"] != description.lower()
        ]
    storage.delete_expense(expenses)
    expenses.to_csv("data/expenses.csv", index=False)