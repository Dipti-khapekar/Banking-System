from Bank import BankAccount

class Bankingsystem:
    def __init__(self):
        self.accounts = []

    def create_account(self):
        account_number = int(input("Enter Account Number: "))
        holder_name = input("Enter your Name: ")
        initial_balance = float(input("Enter Initial Balance: ₹"))

        account = BankAccount(account_number,holder_name,initial_balance)
        self.accounts.append(account)
        print("Account Created successfully!")

    def display_accounts(self):
        pass
    def search_account(self):
        account_number = int(input("Enter Account Number to search: "))

    def deposit_money(self):
        account = self.search_account()

    def withdraw_money(self):
        account = self.search_money()

    def delete_account(self):
        account_number = int(input("Enter Account Number: "))