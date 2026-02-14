#Class

class BankAccount:
    bank_name = "SBI Bank"  #Class Variable
    total_accounts = 0

    def __init__(self, account_holder, balance):
        self.account_holder = account_holder #Instance Variable
        self.balance = balance
        self.transactions = []
        BankAccount.total_accounts += 1 # Increment class variable

    def deposit(self,amount):
        self.balance += amount
        self.transactions.append(f"+{amount}$")
        print(f"Deposited {amount}$. Balance: {self.balance}$")
    
    def withdraw(self, amount):
        if amount > self.balance:
            print(f"Insufficient funds! Balance: {self.balance}$")
        else:
            self.balance -= amount
            self.transactions.append(f"-{amount}$")
            print(f"Withdrawn {amount}$. Balance: {self.balance}$")

    def info(self):
        print(f"{self.account_holder}: {self.balance}$")

    def show_history(self):
        print("Transaction History:")
        for t in self.transactions:
            print(f"  {t}")
    
    def __str__(self):
        return f"BankAccount({self.account_holder}, Balance: {self.balance}$)"

    @classmethod
    def show_total_accounts(cls):
        print(f"Total Number of Accounts in Our Bank is {cls.total_accounts}")


acc1 = BankAccount("Alice", 1000)
acc2 = BankAccount("Bob", 500)

acc1.deposit(200)
acc1.info() 

BankAccount.show_total_accounts()

acc1.withdraw(250)

acc1.show_history()

print(acc1)

#Inheritance

class SavingsAccount(BankAccount):
    def __init__(self, account_holder, balance, interest_rate):
        super().__init__(account_holder,balance)
        self.interest_rate = interest_rate

    def add_interest(self):
        interest = self.balance * self.interest_rate
        self.balance += interest
        print(f"Interest added : {interest}$. New Balance : {self.balance}$")

class CurrentAccount(BankAccount):
    def __init__(self,account_holder,balance,overdraft_limit):
        super().__init__(account_holder,balance)
        self.overdraft_limit = overdraft_limit

    def withdraw(self,amount):
        if amount > self.balance + self.overdraft_limit:
            print("Exceeds overdraft limit!")
        else:
            self.balance -= amount
            print(f"Withdrawn {amount}$. Balance: {self.balance}$")

savings = SavingsAccount("Alice", 1000, 0.05)
savings.deposit(500)
savings.add_interest()

current = CurrentAccount("Bob", 500, 200)
current.withdraw(600)
current.withdraw(200)
current.deposit(300)

#Encapsulation
class BankAccount:
    def __init__(self, account_holder, balance):
        self.__account_holder = account_holder
        self.__balance = balance
        self.__transaction_history = []
    
    @property
    def balance(self):
        return self.__balance
    
    @property
    def account_holder(self):
        return self.__account_holder
    
    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be positive!")
            return
        self.__balance += amount
        self.__transaction_history.append(f"+${amount}")
        print(f"Deposited ${amount}. Balance: ${self.__balance}")
    
    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be positive!")
            return
        if amount > self.__balance:
            print("Insufficient funds!")
            return
        self.__balance -= amount
        self.__transaction_history.append(f"-${amount}")
        print(f"Withdrawn ${amount}. Balance: ${self.__balance}")
    
    def show_history(self):
        print(f"Transaction History for {self.__account_holder}:")
        for transaction in self.__transaction_history:
            print(f"  {transaction}")


account = BankAccount("Alice", 1000)

print(account.balance)

account.deposit(500)         
account.withdraw(200)         
account.withdraw(-50)        
account.withdraw(2000)        

account.show_history()

print(account.balance)        
