class BankAccount:
    def __init__(self,account_number,holder_name,balance=0):
        self.account_number = account_number
        self.holder_name = holder_name
        self.balance = balance

    def deposit(self,amount):
        self.balance += amount
        print("₹{amount} Deposit successfully.")

    def withdraw(self,amount):
        pass

    def display(self):
        print("\nAccount Details")
        print("Account Number:",self.account_number)
        print("Holder Name:",self.holder_name)
        print("Balance: ₹",self.balance)
        print("-" * 20)