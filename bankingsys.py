class zenith:
    def __init__(self,bal):
        self.name=str(input("Enter your name:")) 
        self.bal=bal

    def deposit(self):
        print("-" * 10)
        self.amount=float(input("Enter deposit amount:"))
        self.bal += self.amount
        print("Deposited Successfully")
        print("Current Bal: ",self.bal)
        print("-" * 10)

    def withdraw(self):
        print("-" * 10)
        self.amount=float(input("Enter withdrawal amount:"))
        self.bal -= self.amount
        print("Withdrawal Successful")
        print("Your Bal:", self.bal)
        print("-" * 10)

    def showbal(self):
        print("-" * 10)
        print("Your new bal:",self.bal)


bank1=zenith(70000)
print(bank1.name)
bank1.deposit()
bank1.withdraw()
bank1.showbal()
