# # # 1>
salary=int(input("Enter your salary:"))
if salary<3000:
    tax__rate=5
elif salary<=70000:
    tax__rate=15
else:
    tax_rate=25
print( f"Tax rate is {tax__rate}%")
# 2>
def print_even(a,b):
    for i in range(a,b+1):
        if i%2==0:  
            print(i)
print_even(1,10)

# # 3>
def print_digits(n):
    digits=[]
    while n>0:
        digit=n%10
        digits.append(digit)
        n=n//10
    digits.reverse()
    for digit in digits:
        print(digit)
print_digits(312)
4
def count_digits(n):
    count=0
    while n>0:
        count+=1
        n=n//10
    return count
print(count_digits(678))
# 5>
def sum_digits(n):
    total=0
    while n>0:
        digit=n%10
        total+=digit
        n=n//10
    return total
print(sum_digits(678))
# 6>
for i in range(1,101):
    if i%3==0 | i%5==0:
        print(i)
# 8>
def calculator(a,b,operation):
    if operation=="+":
        return a+b
    elif operation=="-":
        return a-b
    elif operation=="*":
        return a*b
    elif operation=="/":
           if b!=0:
                return a/b
           else:
                return"cannot divided by zero"
    else:
         return "Invalid opeartion"
print(calculator(10,5,"+"))
print(calculator(19,5,"-"))
print(calculator(10,5,"*"))
print(calculator(10,5,"/"))
# 9>
def is_prime(n):
     if n<2:
          return False
     for i in range(1,n+1):
          if i%2==0:
               return True
     return True
print(is_prime(10))
# 7>
while True:
    n=input("Enter the first number=")
    if n=="QUIT":
        break
    n=int(n)
    if n>0:
        print("Positive number")
    elif n<0:
        print("Negative number")
    else:
        print("Zero")

# 10>
secret_number=25
guess_number=int(input("Enter the guess number="))
if guess_number==secret_number:
    print("Correct!")
elif guess_number>secret_number:
    print("too high")

else:
    print("too small")