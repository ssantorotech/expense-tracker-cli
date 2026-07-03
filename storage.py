import pandas as pd
import os


DATA = "data/expenses.csv"
COLUMNS = ["id_expense", "description", "category", "amount", "date"]



def get_next_id(): 
    expenses = load_expenses()
    if expenses.empty:
        return 1
    return expenses['id_expense'].max() + 1

def load_expenses(file_path:str = DATA):
    
    if not os.path.exists(file_path):
        return pd.DataFrame(columns=COLUMNS)
    
    try:
        df = pd.read_csv(file_path)
        
        if df.empty:
            return pd.DataFrame(columns=COLUMNS)

        return df
    
    except pd.errors.EmptyDataError:
        return pd.DataFrame(columns=COLUMNS)

def save_expense(expense: pd.DataFrame, file_path: str = DATA):
    file_exists = os.path.exists(file_path)
    expense.to_csv(file_path, mode='a', header=not file_exists, index=False)

def delete_expense(expense: pd.DataFrame, file_path: str = DATA):
    expense.to_csv(file_path, mode='w', header=False, index=False)