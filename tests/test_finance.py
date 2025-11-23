
import pytest
from models.account import Account
from models.transaction import Transaction
from models.budget import Budget
from managers.account_manager import AccountManager
from managers.transaction_manager import TransactionManager
from managers.budget_manager import BudgetManager
from exceptions import FinanceError
from models.transaction_types import ExpenseTransaction, IncomeTransaction


# Unit Tests

def test_account():
    acc = Account("A1", "Wallet", "cash", "USD")
    expected = {"id": "A1", "name": "Wallet", "type": "cash", "currency": "USD"}
    assert acc.as_dict() == expected

def test_transaction():
    t = Transaction("T1", "A1", "2025-11-23", 1200, "Salary", "Income")
    s = str(t)
    assert "T1" in s and "Salary" in s and "Income" in s

def test_budget():
    b = Budget("B1", "2025-11", "Food", 450)
    s = str(b)
    assert "B1" in s and "Food" in s and "450" in s

def test_expense_income_transaction_signs():
    # negative amount for expense
    exp = ExpenseTransaction("E1", "A1", "2025-11-23", 100, "Shopping", "Food")
    assert exp.amount < 0
    assert str(exp.amount) == str(-abs(100))

    #  positive amount for income
    inc = IncomeTransaction("I1", "A1", "2025-11-23", 200, "Salary", "Income")
    assert inc.amount > 0
    assert str(inc.amount) == str(abs(200))


# Integration Tests

def test_create_account_and_transaction():
    cc_manager = AccountManager()
    tt_manager = TransactionManager()

    # Create account
    cc_manager.create("A1", "Wallet", "cash", "USD")
    acc = cc_manager.read_all()[0]

    # Create transaction linked to account
    tt_manager.create("T1", "A1", "2025-11-23", 60, "Groceries", "Expense", "expense")
    t = tt_manager.read_all()[0]

    assert t.account_id == acc.id
    assert t.amount < 0  # ExpenseTransaction should be negative


# System Test
6
def test_full_workflow():
    # Managers
    cc_manager = AccountManager()
    tt_manager = TransactionManager()
    bb_manager = BudgetManager()

    # Create data
    cc_manager.create("A1", "Wallet", "cash", "USD")
    tt_manager.create("T1", "A1", "2025-11-23", 60, "Groceries", "Expense", "expense")
    bb_manager.create("B1", "2025-11", "Food", 450)

    # Filenames for testing
    acc_file = "test_accounts.csv"
    trans_file = "test_transactions.csv"
    budget_file = "test_budgets.csv"

    # Save CSVs
    cc_manager.save_to_csv(acc_file)
    tt_manager.save_to_csv(trans_file)
    bb_manager.save_to_csv(budget_file)

    # Clear managers
    cc_manager.accounts = []
    tt_manager.transactions = []
    bb_manager.budgets = []

    # Load CSVs
    cc_manager.load_from_csv(acc_file)
    tt_manager.load_from_csv(trans_file)
    bb_manager.load_from_csv(budget_file)

    # Check loaded data
    assert len(cc_manager.accounts) == 1
    assert len(tt_manager.transactions) == 1
    assert len(bb_manager.budgets) == 1

    # Check data integrity
    assert cc_manager.accounts[0].name == "Wallet"
    assert tt_manager.transactions[0].description == "Groceries"
    assert bb_manager.budgets[0].limit_amount == 450

