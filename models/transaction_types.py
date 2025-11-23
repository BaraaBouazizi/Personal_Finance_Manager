from .transaction import Transaction 

class ExpenseTransaction(Transaction):
    def __init__(self, id, account_id, date, amount, description, category):
        super().__init__(id, account_id, date, -abs(amount), description, category)
class IncomeTransaction(Transaction):
     def __init__(self, id, account_id, date, amount, description, category):
        super().__init__(id, account_id, date, abs(amount), description, category)

def __str__(self):
    return (
        f"{self.id} | {self.date} | Account: {self.account_id} | "
        f"{'Expense' if self.amount < 0 else 'Income'} | "
        f"Amount: {self.amount} | Category: {self.category} | {self.description}"
    )
