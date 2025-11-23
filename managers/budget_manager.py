from models.budget import Budget
from storage.csv_storage import CSVStorage
from exceptions import NotFoundError, ValidationError

class BudgetManager:
    def __init__(self):
        self.budgets = []

    # CREATE budget
    def create(self, id, month, category, limit_amount):
        # Check duplicate ID
        if any(budget.id == id for budget in self.budgets):
            raise ValidationError("Duplicate budget ID.")
        
        budget = Budget(id, month, category, limit_amount)
        self.budgets.append(budget)

    # READ all budgets
    def read_all(self):
        return self.budgets

    # UPDATE budget
    def update(self, id, **kwargs):
        budget = self.get(id)
        for key, value in kwargs.items():
            setattr(budget, key, value)

    # DELETE budget
    def delete(self, id):
        budget = self.get(id)
        self.budgets.remove(budget)

    # GET one budget by ID
    def get(self, id):
        for budget in self.budgets:
            if budget.id == id:
                return budget
        raise NotFoundError("Budget not found.")

    # SAVE to CSV
    def save_to_csv(self, filename='budgets.csv'):
        data = [budget.as_dict() for budget in self.budgets]
        CSVStorage.save(filename, data, data[0].keys() if data else [])

    # LOAD from CSV
    def load_from_csv(self, filename='budgets.csv'):
        self.budgets = [Budget(**row) for row in CSVStorage.load(filename)]