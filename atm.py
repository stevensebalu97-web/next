balance = 100000
pin = 1234

print("Welcome, how can I help you?")
entered_pin = int(input("ENTER YOUR PIN: "))

if entered_pin == pin:
    print("1.check Balance")
    print("2.deposit Funds")
    print("3.withdraw Funds")
    print("4.exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        print("Your balance is", balance)
    elif choice == 2:
        deposit_amount = int(input("Enter the amount to deposit: "))
        balance = balance + deposit_amount
        print("New balance is", balance)
    elif choice == 3:
        withdraw_amount = int(input("Enter the amount to withdraw: "))
        if withdraw_amount <= balance:
            balance = balance - withdraw_amount
            print("New balance is", balance)
        else:
            print("Insufficient funds")
    elif choice == 4:
        print("Thank you")
    else:
        print("Invalid choice")
else:
    print("incorrect pin! ACCESS DENIED")

    
