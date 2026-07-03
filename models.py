from dataclasses import dataclass

@dataclass
class Expense:
    id_expense: int
    description: str
    category: str
    amount: float
    date: str