# # welcome to apna college prime 3.0 batch
# 1>
name=input("Enter your name:")
age=int(input("Enter your age:"))
print(f"Hello {name},you are {age} years old!")
# # 2>
a=int(input("Enter the first number  "))
b=int(input("Enter the second number "))
print("sum=",a+b)
print("difference=",a-b)
print("product=",a*b)
print("quitient=",a/b)
#3>
a=int(input("Enter the first number"))
b=int(input("Enter the second number"))
c=float(input("Enter the third number"))
a=float(a)
b=float(b)
avg=(a+b+c)/3
print("avg is=",avg)
# 4>
num=int(input("Enter the  number"))

a=int(num)
b=float(num)
c=str(num)
print(a,type(a))
print(b,type(b))
print(c,type(c))
# 5>
x=10+3*2**2
print(x)
# 6>
a=int(input("Enter the first number="))
b=int(input("Enter the second number="))
temp=a
a=b
b=temp
print("After swapping   first value become :",a)
print("After swapping  second the value become:",b)
# 7>
celsius=float(input("Enter temperature in celsius:"))
faharenheit=(celsius*(9/5))+32
print(f"  Temparature in faharenheit is:{faharenheit}")
# 8>
r=float(input("Enter radius:"))
area=3.14*r**2
print("Area  of the circle is:", area)
# 9>
p=float(input("Enter principal:"))
r=float(input("Enter rate:"))
t=float(input("Enter time:"))
si=(p*r*t)/100
print("Simple Interest=",si)
#10>
num=float(input("Enter a decimal number:"))
integer_num=int(num)
fractional_num=num-integer_num
print("integer number is:",integer_num)
print("fractional number is:",fractional_num)