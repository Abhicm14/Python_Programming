class PersonAccount:
    def __init__(self,firstname,lastname):
        self.firstname = firstname
        self.lastname = lastname
        self.incomes = set()
        self.expenses = set()

    def add_income(self,amount,description):
        self.incomes.add((amount,description))
        print(f"Income added: ${amount:.2f} - {description}")

    def add_expense(self,amount,description):
        self.expenses.add((amount,description))
        print(f"Expense added: ${amount:.2f} - {description}")

    def total_income(self):
        return sum(income[0] for income in self.incomes)

    def total_expense(self):
        return sum(expense[0] for expense in self.expenses)

    def account_balance(self):
        return self.total_income() - self.total_expense()
    
    def account_info(self):
        info = []
        info.append('=' * 50)
        info.append(f"ACCOUNT INFORMATION")
        info.append("=" * 50)
        info.append(f"Account Holder: {self.firstname} {self.lastname}")
        info.append("-" * 50)

        # Income section
        info.append("\nINCOMES:")
        if self.incomes:
            for amount, description in sorted(self.incomes, key=lambda x: x[0], reverse=True):
                info.append(f"  + ${amount:>10.2f} | {description}")
        else:
            info.append("  No incomes recorded")
        info.append(f"  {'\u2500' * 30}")
        info.append(f"  Total Income: ${self.total_income():>10.2f}")
        
        # Expense section
        info.append("\nEXPENSES:")
        if self.expenses:
            for amount, description in sorted(self.expenses, key=lambda x: x[0], reverse=True):
                info.append(f"  - ${amount:>10.2f} | {description}")
        else:
            info.append("  No expenses recorded")
        info.append(f"  {'\u2500' * 30}")
        info.append(f"  Total Expenses: ${self.total_expense():>10.2f}")
        
        # Balance section
        info.append("\n" + "=" * 50)
        balance = self.account_balance()
        status = "POSITIVE" if balance >= 0 else "NEGATIVE"
        info.append(f"ACCOUNT BALANCE: ${balance:>10.2f} ({status})")
        info.append("=" * 50)
        
        return "\n".join(info)

if __name__ == "__main__":
    # Create a new account
    account = PersonAccount("John", "Doe")
    
    # Add incomes
    print("\n--- Adding Incomes ---")
    account.add_income(5000, "Monthly Salary")
    account.add_income(500, "Freelance Project")
    account.add_income(200, "Stock Dividends")
    account.add_income(100, "Birthday Gift")
    
    # Add expenses
    print("\n--- Adding Expenses ---")
    account.add_expense(1500, "Rent")
    account.add_expense(300, "Groceries")
    account.add_expense(150, "Utilities")
    account.add_expense(100, "Internet & Phone")
    account.add_expense(200, "Transportation")
    account.add_expense(50, "Entertainment")
    
    # Display account information
    print("\n")
    print(account.account_info())
    
    # Individual method calls
    print("\n--- Individual Method Calls ---")
    print(f"Total Income: ${account.total_income():.2f}")
    print(f"Total Expenses: ${account.total_expense():.2f}")
    print(f"Account Balance: ${account.account_balance():.2f}")