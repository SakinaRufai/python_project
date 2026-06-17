def banking_ussd():
    balance = 100000
    code=input("Dial USSD Code:")

    if code =="*555#":
        while True:
            print("-" * 10)
            print("Welcome to Your Bank App!")
            print("\n***OPTION MENU***")
            print("1.Check Balance")
            print("2.Transfer Money")
            print("3.Buy Airtime")
            print("4.Exit")

            choice=input("Select an option:")

            if choice=="1":
                print("Your account balance is #",balance)

            elif choice=="2":
                account=input("Enter account number:")
                amount=int(input("Enter amount to transfer:"))

                if amount <= balance:
                    balance-= amount
                    print("#",amount,"Transfer successful to",account)
                    print("Remaining Balance:", balance)
                else:
                   print("Insufficient Balance.")

            elif choice=="3":
                 amount=int(input("Enter airtime amount:"))

                 if amount <= balance:
                     balance-=amount
                     print("Airtime recharge successful.")
                     print("Remaining Balance:", balance)
                 else:
                     print("Insufficient Balance.")

            elif choice =="4":
               print("Thank you for banking with us.")
               print("Your Current Account Balance is:", balance)
               break
               
            else:
                print("Invalid choice.Try again!.")
                break

    else:
        print("Invalid USSD code.")

banking_ussd()