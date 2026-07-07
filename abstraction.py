# Absrtaction Example

# class Car:
#     def __init__(self):
#         self.acc=False
#         self.brc=False
#         self.clutch=False
#     def start(self):
#         self.acc=True
#         self.brc=True
#         self.clutch=True
#         print("Car Starting....")


# s1=Car()
# s1.start()
  
# class Account:
#     def __init__(self,bal,acc):
#         self.balance=bal
#         self.account_no=acc

#     def debit(self,amount):
#         self.balance-=amount
#         print("Rs",amount,"was debited")
#         print("Total Balance=",self.get_balance())
#     def credit(self,amount):
#         self.balance+=amount
#         print("Rs",amount,"was Credited")
#         print("Total Balance=",self.get_balance())
#     def get_balance(self):
#         return self.balance


# acc1=Account(10000,1234)
# acc1.debit(1000)
# acc1.credit(500)
# acc1.credit(5000)

 
class Person:
    def __init__(self):
        self.__name = "Rutuja"

    def __hello(self):
        print("Hello Person")

    def welcome(self):
        self.__hello()


p1 = Person()
p1.welcome()