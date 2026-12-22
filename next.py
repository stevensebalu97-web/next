import builtins

builtins.print("welcome to our ATM how can i help you?")

pin = 1234
attempts = 3

for attempt in range(attempts):
    entered_pin = int(input("enter your pin:"))
    if entered_pin == pin:
        print("1.check balance")
        print("2.deposit funds")
        print("3.withdraw funds")
        print("4.exit")

        case = int(input("enter your choice:"))
        balance = 100000000
        match case:
            case 1:
                print("your balance is", balance)
            case 2:
                deposit_amount = int(input("enter the amount to deposit:"))
                balance = deposit_amount + balance
                print("your updated balance is", balance)
            case 3:
                withdraw_amount = int(input("enter the amount to withdraw:"))
                if withdraw_amount <= balance:
                    balance = balance - withdraw_amount
                    print("your updated balance is", balance)
                else:
                    print("insufficient funds")
            case 4:
                print("thank you for using our ATM")
        break
    else:
        print("incorrect pin")
        print("please enter correct pin")
else:
    print("many attempts account locked")
        
    
