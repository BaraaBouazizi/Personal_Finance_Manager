
class Account:
    def __init__(self, id, name, type, currency):
        self.id = id
        self.name = name
        self.type = type
        self.currency = currency

    def as_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "type": self.type,
            "currency": self.currency
        }

    def __str__(self):
       return f"{self.id} - {self.name} | {self.type} | {self.currency}"

    


    