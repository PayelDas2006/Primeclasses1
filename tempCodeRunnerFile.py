import math
def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def mul(a,b):
    return a*b
def div(a,b):
    return a/b
print("1.Addition:")
print("2.substraction")
print("3.multiplication")
print("4.division")
ch=int(input("Enter choice="))
if  ch in [1,2,3,4]:
    a=float(input("Enter first number="))
    b=float(input("Enter second number="))
    if ch==1:
        print(add(a,b))
    elif ch==2:
        print(sub(a,b))
    elif ch==3:
        print(mul(a,b))
    else:
        print(div(a,b))
else:
    print("Invaild input")
    