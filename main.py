
from managers.account_manager import AccountManager
from managers.transaction_manager import TransactionManager
from managers.budget_manager import BudgetManager
from exceptions import FinanceError

def main():
    account_manager = AccountManager()
    transaction_manager = TransactionManager()
    budget_manager = BudgetManager()

    while True:
        print("\n=== Personal Finance Manager ===")
        print("1. Manage Accounts")
        print("2. Manage Transactions")
        print("3. Manage Budgets")
        print("4. Save to CSV")
        print("5. Load from CSV")
        print("6. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            manage_accounts(account_manager)
        elif choice == "2":
            manage_transactions(transaction_manager)
        elif choice == "3":
            manage_budgets(budget_manager)
        elif choice == "4":
            save_all(account_manager, transaction_manager, budget_manager)
        elif choice == "5":
            load_all(account_manager, transaction_manager, budget_manager)
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")


#Account Submenu
def manage_accounts(manager):
    while True:
        print("\n--- Manage Accounts ---")
        print("1. List Accounts")
        print("2. Create Account")
        print("3. Update Account")
        print("4. Delete Account")
        print("5. Back")

        choice = input("Choose an option: ")

        try:
            if choice == "1":
                for acc in manager.read_all():
                    print(acc)
            elif choice == "2":
                id = input("ID: ")
                name = input("Name: ")
                account_type = input("Account Type (cash/bank): ").strip().lower()
                if account_type not in ["cash", "bank"]:
                    print("Invalid account type. Use 'cash' or 'bank'.")
                    continue
                currency = input("Currency: ")
                bank_name = None
                if account_type == "bank":
                    bank_name = input("Bank Name: ").strip()
                    if not bank_name:
                        print("Bank name is required for bank accounts.")
                        continue
                manager.create(id, name, account_type, currency, bank_name)
                print("Account created.")
            elif choice == "3":
                id = input("ID to update: ")
                print("Enter new values (leave blank to skip):")
                name = input("New Name: ")
                account_type = input("New Account Type (cash/bank): ").strip().lower()
                currency = input("New Currency: ")
                bank_name = None
                if account_type == "bank":
                    bank_name = input("New Bank Name: ").strip()
                updates = {}
                if name: updates["name"] = name
                if account_type:
                    if account_type not in ["cash", "bank"]:
                        print("Invalid account type. Use 'cash' or 'bank'.")
                        continue
                    updates["type"] = account_type
                if currency: updates["currency"] = currency
                if bank_name: updates["bank_name"] = bank_name
                if updates:
                    manager.update(id, **updates)
                    print("Account updated.")
                else:
                    print("No changes made.")
            elif choice == "4":
                id = input("ID to delete: ")
                manager.delete(id)
                print("Account deleted.")
            elif choice == "5":
                break
            else:
                print("Invalid choice.")
        except FinanceError as e:
            print(f"Error: {e}")

#transaction submenu
def manage_transactions(manager):
    while True:
        print("\n--- Manage Transactions ---")
        print("1. List Transactions")
        print("2. Create Transaction")
        print("3. Update Transaction")
        print("4. Delete Transaction")
        print("5. Back")

        choice = input("Choose an option: ")

        try:
            if choice == "1":
                for t in manager.read_all():
                    print(t)
            elif choice == "2":
                id = input("ID: ")
                account_id = input("Account ID: ")
                date = input("Date (YYYY-MM-DD): ")
                transaction_type = input("Transaction Type (expense/income): ").strip().lower()
                if transaction_type not in ["expense", "income"]:
                    print("Invalid transaction type. Use 'expense' or 'income'.")
                    continue
                try:
                    amount = float(input("Amount: "))
                except ValueError:
                    print("Invalid amount. Transaction not created.")
                    continue
                description = input("Description: ")
                category = input("Category: ")
                manager.create(id, account_id, date, amount, description, category, transaction_type)
                print("Transaction created.")
            elif choice == "3":
                id = input("ID to update: ")
                print("Enter new values (leave blank to skip):")
                account_id = input("New Account ID: ")
                date = input("New Date: ")
                amount = input("New Amount: ")
                description = input("New Description: ")
                category = input("New Category: ")
                updates = {}
                if account_id: updates["account_id"] = account_id
                if date: updates["date"] = date
                if amount:
                    try:
                        updates["amount"] = float(amount)
                    except ValueError:
                        print("Invalid amount. Update cancelled.")
                        continue
                if description: updates["description"] = description
                if category: updates["category"] = category
                if updates:
                    manager.update(id, **updates)
                    print("Transaction updated.")
                else:
                    print("No changes made.")
            elif choice == "4":
                id = input("ID to delete: ")
                manager.delete(id)
                print("Transaction deleted.")
            elif choice == "5":
                break
            else:
                print("Invalid choice.")
        except FinanceError as e:
            print(f"Error: {e}")
#budget submenu           
def manage_budgets(manager):
    while True:
        print("\n--- Manage Budgets ---")
        print("1. List Budgets")
        print("2. Create Budget")
        print("3. Update Budget")
        print("4. Delete Budget")
        print("5. Back")

        choice = input("Choose an option: ")

        try:
            if choice == "1":
                for b in manager.read_all():
                    print(b)
            elif choice == "2":
                id = input("ID: ")
                month = input("Month (YYYY-MM): ")
                category = input("Category: ")
                try:
                    limit_amount = float(input("Limit Amount: "))
                except ValueError:
                    print("Invalid amount. Budget not created.")
                    continue
                manager.create(id, month, category, limit_amount)
                print("Budget created.")
            elif choice == "3":
                id = input("ID to update: ")
                print("Enter new values (leave blank to skip):")
                month = input("New Month: ")
                category = input("New Category: ")
                limit_amount = input("New Limit Amount: ")
                updates = {}
                if month: updates["month"] = month
                if category: updates["category"] = category
                if limit_amount:
                    try:
                        updates["limit_amount"] = float(limit_amount)
                    except ValueError:
                        print("Invalid amount. Update cancelled.")
                        continue
                if updates:
                    manager.update(id, **updates)
                    print("Budget updated.")
                else:
                    print("No changes made.")
            elif choice == "4":
                id = input("ID to delete: ")
                manager.delete(id)
                print("Budget deleted.")
            elif choice == "5":
                break
            else:
                print("Invalid choice.")
        except FinanceError as e:
            print(f"Error: {e}")

#Save and load
def save_all(account_manager, transaction_manager, budget_manager):
    try:
        account_manager.save_to_csv()
        transaction_manager.save_to_csv()
        budget_manager.save_to_csv()
        print("All data saved to CSV.")
    except FinanceError as e:
        print(f"Error saving data: {e}")


def load_all(account_manager, transaction_manager, budget_manager):
    try:
        # Load CSVs
        account_manager.load_from_csv()
        transaction_manager.load_from_csv()
        budget_manager.load_from_csv()
        print("\n✅ All data loaded from CSV.\n")
        
        # Display Accounts
        print("--- Accounts ---")
        for acc in account_manager.read_all():
            print(acc)

        # Display Transactions
        print("\n--- Transactions ---")
        for t in transaction_manager.read_all():
            print(t)

        # Display Budgets
        print("\n--- Budgets ---")
        for b in budget_manager.read_all():
            print(b)

        print("\n✅ Finished displaying all loaded data.\n")

    except (FinanceError) as e:
        print(f"Error loading data: {e}")



if __name__ == "__main__":
    main()
