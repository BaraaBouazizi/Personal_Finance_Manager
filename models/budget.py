class Budget:
    def __init__(self, id, month, category, limit_amount ):
        self.id=id
        self.month=month
        self.category=category
        self.limit_amount=int(limit_amount)

    def as_dict(self):
        return {
            "id": self.id,
            "month": self.month,
            "category": self.category,
            "limit_amount": self.limit_amount
        }    

    def __str__(self):
        return f"{self.id} | {self.month} | {self.category} | Limit: {self.limit_amount}"            
