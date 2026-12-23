# class BankAccount:
#     def __init__(self,account_no,owner_name,balance):
#         self.account_no=account_no
#         self.owner_name=owner_name
#         self.balance=balance
#     def deposit(self,amount):
#         self.balance+=amount
#         print("Money Deposite")
#     def withdraw(self,amount):
#         if self.balance>=amount:
#             self.balance-=amount
#             print("Withdraw money from the account")
#         else:
#             print("insufficient balance")
#     def check_balance(self):
#         print("balance:",self.balance)
# b=BankAccount(101,"Payel",45000)
# b.deposit(10000)
# b.withdraw(7000)
# b.check_balance()
# 2>
# class Student:
#     def __init__(self,name, roll_no,marks):
#         self.__name=name
#         self.__roll_no=roll_no
#         self.__marks=marks
#     def get_name(self):
#         return self.__name
#     def set_name(self,name):
#         if name!=" ":
#             self.__name=name
#     def get_roll_no(self):
#         return self.__roll_no
#     def set_roll_no(self,roll_no):
#         if 1<=roll_no<=100:
#             self.__roll_no=roll_no
#     def get_marks(self):
#         return self.__marks
#     def set_marks(self,marks):
#         if marks>=0:
#             self.__marks=marks
# s=Student("Payel",10,56)
# print(s.get_name())
# print(s.get_roll_no())
# print(s.get_marks())
# s.set_marks(70)
# print(s.get_marks())
# # 3>
# class Person:
#     def __init__(self,name,age=None,adress="khanpur"):
#         self.name=name
#         self.age=age
#         self.adress=adress
#     def display(self):
#         print(self.name,self.age,self.adress)
# s1=Person("Payel")
# s2=Person("Payel",20)
# s3=Person("Payel",20,"Kolkata")
# s1.display()
# s2.display()
# s3.display()
# 3>
class Player:
    player_count=0
    def __init__(self,name,level):
        self.name=name
        self.level=level
    def display(self):
        print(self.name,self.level)
p1=Player("Payel",1)
p2=Player("sayan",2)
p3=Player("Amit",3)
p1.display()
p2.display()
p3.display()
print("Total players:",Player.player_count)





