from .account import Account

class CashAccount(Account):
    def __init__(self, id, name, currency):
        super().__init__(id, name, "cash", currency)


class BankAccount(Account):
    def __init__(self, id, name, bank_name, currency):
        super().__init__(id, name, "bank", currency)
        self.bank_name = bank_name
    
    def as_dict(self):
        result = super().as_dict()
        result["bank_name"] = self.bank_name
        return result
    
    def __str__(self):
        return f"{self.id} - {self.name} | {self.type} | {self.bank_name} | {self.currency}"