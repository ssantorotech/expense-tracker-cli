from models import Expense
import transactions
import ui


class Menu():
    def display(self):
        while True:
            print("1. Add Expense")
            print("2. Show Expenses")
            print("3. Delete Expense")
            print("4. Filter expenses by month")
            print("5. Filter expenses by ID")
            print("6. Filter expenses by category")
            print("7. Exit")
            choice = input("Choose an option: ")
            
            match choice:
                
                case "1":
                    id_expense, description, category, amount, date = ui.get_expense_data()
                    try:
                        expense = Expense(id_expense, description, category, amount, date)
                        transactions.add_expense(expense)
                    except ValueError as e:
                        print(e)
                case "2":
                    transactions.show_expenses()
                case "3":
                    description = ui.get_description_to_delete()
                    transactions.delete_expense(description)
                    print("Expense deleted successfully.")
                case "4":
                    transactions.filter_expenses_by_month()
                case "5":
                    transactions.filter_expenses_by_id()
                case "6":
                    transactions.filter_expenses_by_category()
                case "7":
                    break