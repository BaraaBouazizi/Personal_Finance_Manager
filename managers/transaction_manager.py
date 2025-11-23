from models.transaction import Transaction
from models.transaction_types import ExpenseTransaction, IncomeTransaction
from storage.csv_storage import CSVStorage
from exceptions import NotFoundError, ValidationError

class TransactionManager:
    def __init__(self):
        self.transactions = []

    # CREATE transaction
    def create(self, id, account_id, date, amount, description, category, transaction_type="expense"):
        # Check duplicate ID
        if any(trans.id == id for trans in self.transactions):
            raise ValidationError("Duplicate transaction ID.")
        
        if transaction_type.lower() == "expense":
            transaction = ExpenseTransaction(id, account_id, date, amount, description, category)
        elif transaction_type.lower() == "income":
            transaction = IncomeTransaction(id, account_id, date, amount, description, category)
        else:
            # Fallback to base Transaction
            transaction = Transaction(id, account_id, date, amount, description, category)
        self.transactions.append(transaction)

    # READ all transactions
    def read_all(self):
        return self.transactions
    
    #UPDATE transaction
    def update(self, id, **kwargs): 
      transaction = self.get(id) 
      for key, value in kwargs.items(): 
        setattr(transaction, key, value)

    # DELETE transaction
    def delete(self, id):
        transaction = self.get(id)
        self.transactions.remove(transaction)

    # GET one transaction by ID
    def get(self, id):
        for trans in self.transactions:
            if trans.id == id:
                return trans
        raise NotFoundError("Transaction not found.")

    # SAVE to CSV
    def save_to_csv(self, filename='transactions.csv'):
        data = [trans.as_dict() for trans in self.transactions]
        CSVStorage.save(filename, data, data[0].keys() if data else [])

    # LOAD from CSV
    def load_from_csv(self, filename='transactions.csv'):
        rows = CSVStorage.load(filename)
        self.transactions = []
        for row in rows:
            amount = float(row['amount'])
            
            if amount < 0:
                
                transaction = ExpenseTransaction(
                    row['id'], 
                    row.get('account_id') or row.get('accound_id', ''), 
                    row['date'], 
                    abs(amount), 
                    row['description'], 
                    row['category']
                )
            else:
                
                transaction = IncomeTransaction(
                    row['id'], 
                    row.get('account_id') or row.get('accound_id', ''), 
                    row['date'], 
                    abs(amount), 
                    row['description'], 
                    row['category']
                )
            self.transactions.append(transaction)
 