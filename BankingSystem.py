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
        for account in self.accounts:
            if len(self.accounts) == 0:
                print("No Accounts Available.")
                return
                
        print("\nAccounts List:")
        print(self.accounts)
        print("-" * 40)

    def search_account(self):
        account_number = int(input("Enter Account Number to search: "))

    def deposit_money(self):
        account_number = int(input("Enter Account No: "))

        for account in self.accounts:
            amount = int(input("Enter Amount to Deposit:"))
            if amount <= self.initial_balance:
                self.initial_balance =+ amount
                print("Deposit successfully!")
            else:
                print("Insufficiant amount!")

        print("Invalid Account No.")


    def withdraw_money(self):
        account = self.search_money()

    def delete_account(self):
        account_number = int(input("Enter Account Number: "))

        for account in self.accounts:
            if account.account_number == account_number:
                self.accounts.remove(account)
                print("Account Deleted successfully!")
                return
            
        print("Invalid Account Number!")