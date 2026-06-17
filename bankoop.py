class bank:
    def __init__(self,cust_name,bal):
        self.cust_name=cust_name
        self.bal=bal

    def deposit(self,amount):
        self.amount=amount
        self.bal += self.amount
        print("Your Balance Is::",self.bal)

    def withdraw(self,amount):
        self.amount=amount
        self.bal -= self.amount
        print("Successful Withdraw")
        print("-" * 10)
        print("Your Bal:", self.bal)

    def transfer(self,amount):
        self.amount=amount
        self.bal -= self.amount
        print("Transfer Successful")

    def showbal(self):
        print("Your new bal:",self.bal)

bank1=bank("Ali",8000)
bank2=bank("Samraa",1000)
print(bank2.cust_name)
bank1.deposit(5000)
bank1.withdraw(500)
bank1.transfer(2000)
bank1.showbal()
