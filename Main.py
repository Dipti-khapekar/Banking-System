from BankingSystem import Bankingsystem

bs = Bankingsystem()

while True:
    print("\n==== BANKING SYSTEM ====")
    print("1. Create Account")
    print("2. Display All Accounts")
    print("3. search Account")
    print("4. Deposit Money")
    print("5. Withdraw Money")
    print("6. Delete account")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        bs.create_account()
        
    elif choice == "2":
        bs.display_accounts()

    elif choice == "3":
        bs.search_account()

    elif choice == "4":
        bs.deposit_money()

    elif choice == "5":
        bs.withdraw_money()
        
    elif choice == "6":
        bs.delete_account()

    elif choice == "7":
        print("Thank you for using Banking System!")
        break
    else:
        print("Invalid choice!")