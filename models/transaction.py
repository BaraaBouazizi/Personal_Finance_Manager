class Transaction:
    def __init__(self,id, account_id, date, amount, description, category) :
        self.id=id
        self.account_id=account_id
        self.date=date
        self.amount=amount
        self.description=description
        self.category=category
    def as_dict(self):
        return{
            "id":self.id,
            "account_id":self.account_id,
            "date":self.date,
            "amount":self.amount,
            "description":self.description,
            "category":self.category
        }
    
    def __str__(self):
        return f"{self.id}: {self.date} | {self.account_id} | {self.category} | {self.amount} | {self.description}"
        