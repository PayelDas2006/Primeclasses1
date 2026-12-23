# # s=input("Enter a string:")
# # if s==s[::-1]:
# #     print("Pallindrome")
# # else:
# #     print("Not Pallindrome")
# # 2>
# # numbers=[1,2,3,4,5,6]
# # total=sum(numbers)
# # # avg=total/len(numbers)
# # # print("Average=",avg)
# # # 3>
# # list1=list(map(int,input("Enter first list:").split()))
# # list2=list(map(int,input("Enter second list:").split()))
# # result=list1+list2
# # result.sort()
# # print("Merged the list element by sort function:",result)
# # 4>
# # numbers=(1,2,3,4,5,6,7)
# # even=()
# # odd=()
# # for n in numbers:
# #     if n%2==0:
# #         even=even+(n,)
# #     else:
# #         odd=odd+(n,)
# # print("Even numebers=",even)
# # print("odd numebers=",odd)
# # 5>
# students={"Riya":80}
# print("A - Add a student")
# print("B- update a student")
# print("A - search a student")
# print("A - Display a student")
# choice=input("Enter student choice:").upper()
# if choice=="A":
#     name=input("Enter student name:")
#     marks=input("Enter student marks:")
#     students[name]=marks
# elif choice=="B":
#     name=input("Enter student name:")
#     marks=input("Enter student marks:")
#     students[name]=marks
# elif choice=="C":
#     name=input("Enter student name:")
#     print(students.get(name,"Student not found"))
# elif choice=="D":
#     print(students)
# print(students)
# 6>
# words=["apple","banana","kiwi","cherry","mango"]
# result={}
# for word in words:
#     result[word]=len(words)
# print(result)
# 7>
# s=input("Enter a string:")
# count=0
# for ch in s:
#     if ch==" ":
#         count+=1

# print("Number  of spaces: ",count)
# 8>
list1=[1,2,3,4,5]
list2=[7,10,9,6,8]
common=False
for n in list1:
    if n in list2:
        common=True
if common==False:
    print("Match does not found")
else:
    print("Match is found")
#  on other method
list1=[1,2,3,4,5]
list2=[7,10,9,6,8]
for n in list1:
    if n in list2:
        print("Common elements found")
        break
else:
    print("No common elements are found there")

# 9>
numbers=[1,2,3,1,2,3,4,5,6]
for n in numbers:
    if numbers.count(n)>1:
        print(n)

# 10>
s=input("Enter a string:")
unique=" "
for ch in s:
    if ch not in unique:
        unique+=ch
print("Unique character:",unique)
print("count:",len(unique))


