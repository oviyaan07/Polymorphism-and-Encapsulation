class Bankaccount:
    def __init__(self,owner,balance=0):
        self.owner=owner
        self.__balance=balance
    
    def deposit(self,amount):
        if amount>0:
            self.__balance+=amount
            print(f"deposited {amount} successfully new balance {self.__balance}")
        else:
            print("deposited amount should be greater than 0")
    
    def withdraw(self,amount):
        if amount>0 and amount<self.__balance:
            self.__balance-=amount
            print(f"withdrew {amount} successfully remaining balance {self.__balance}")
        else:
            print("insufficient balance")
    
    def getbal(self):
        print(f"you balance is {self.__balance}")

a1=Bankaccount("rahul",5000)
a1.deposit(2000)
a1.withdraw(3000)
a1.withdraw(15000)
print(a1.__balance)