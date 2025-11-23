from models.account import Account
from models.account_types import CashAccount, BankAccount
from storage.csv_storage import CSVStorage
from exceptions import NotFoundError, ValidationError

class AccountManager:
    def __init__(self):
        self.accounts = []

    # CREATE account
    def create(self, id, name, account_type, currency, bank_name=None):
        # Check duplicate ID
        if any(acc.id == id for acc in self.accounts):
            raise ValidationError("Duplicate account ID.")
        
        if account_type.lower() == "cash":
            account = CashAccount(id, name, currency)
        elif account_type.lower() == "bank":
            if not bank_name:
                raise ValidationError("Bank name is required for bank accounts.")
            account = BankAccount(id, name, bank_name, currency)
        else:
            # Fallback to base Account for other types
            account = Account(id, name, account_type, currency)
        self.accounts.append(account)

    # READ all accounts
    def read_all(self):
        return self.accounts

    # UPDATE account
    def update(self, id, **kwargs):
        account = self.get(id)
        for key, value in kwargs.items():
            setattr(account, key, value)

    # DELETE account
    def delete(self, id):
        account = self.get(id)
        self.accounts.remove(account)

    # GET one account by ID
    def get(self, id):
        for acc in self.accounts:
            if acc.id == id:
                return acc
        raise NotFoundError("Account not found.")

    # SAVE to CSV
    def save_to_csv(self, filename='accounts.csv'):
        data = [acc.__dict__ for acc in self.accounts]
        CSVStorage.save(filename, data, data[0].keys() if data else [])

    # LOAD from CSV
    def load_from_csv(self, filename='accounts.csv'):
        rows = CSVStorage.load(filename)
        self.accounts = []
        for row in rows:
            account_type = row.get('type', '').lower()
            if account_type == 'cash':
                account = CashAccount(row['id'], row['name'], row['currency'])
            elif account_type == 'bank':
                bank_name = row.get('bank_name', '')
                account = BankAccount(row['id'], row['name'], bank_name, row['currency'])
            else:
                # Fallback to base Account
                account = Account(row['id'], row['name'], row.get('type', ''), row['currency'])
            self.accounts.append(account)
