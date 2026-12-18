# 1. First and Last Item
# n=int(input("How many Numbers DO You Want:"))
# my_list=[]
# for i in range(n):
#     num=int(input(f"Enter Your {i+1} Number: "))
#     my_list.append(num)
# print(my_list)
# print("First:",my_list[0])
# print("Last:",my_list[-1])

#2
# n=int(input("How many Colors DO You Want:"))
# colors=[]
# for i in range(n):
#     color=(input(f"Enter Your {i+1} Color: "))
#     colors.append(color)
# # print(colors)
# print(colors[2])


#3. Access from the End
# n=int(input("How many Food Items DO You Want:"))
# foods=[]
# for i in range(n):
#     food=(input(f"Enter Your {i+1} Food: "))
#     foods.append(food)
# # print(colors)
# print(foods[-2])

#4.. Update a List Item
# n=int(input("How many Numbers DO You Want:"))
# my_list=[]
# for i in range(n):
#     num=int(input(f"Enter Your {i+1} Score: "))
#     my_list.append(num)

# my_list[1]=85
# print(my_list)

#5. Get the First Three Items
# n=int(input("How many Numbers DO You Want:"))
# my_list=[]
# for i in range(n):
#     num=int(input(f"Enter Your {i+1} Number: "))
#     my_list.append(num)
# print(my_list)
# print("Output:",my_list[0:3])

#6. Get Items from the Middle to the End
# n=int(input("How many Letters DO You Want:"))
# my_list=[]
# for i in range(n):
#     letter=(input(f"Enter Your {i+1} Letter: "))
#     my_list.append(letter)
# print(my_list[2:])

#7.
# n=int(input("How many Numbers DO You Want:"))
# my_list=[]
# for i in range(n):
#     num=int(input(f"Enter Your {i+1} Score: "))
#     my_list.append(num)

# print(my_list[0:len(my_list):2])

#8
# n=int(input("How many Letters DO You Want:"))
# my_list=[]
# for i in range(n):
#     letter=(input(f"Enter Your {i+1} Letter: "))
#     my_list.append(letter)
# print(my_list[::-1])

#9
# n=int(input("How many Numbers DO You Want:"))
# my_list=[]
# for i in range(n):
#     num=int(input(f"Enter Your {i+1} Score: "))
#     my_list.append(num)
# my_list.append(20)
# print(my_list)

#10
# n1=int(input("Enter numbers of ele do you want in list 1:"))
# n2=int(input("Enter numbers of ele do you want in list 2:"))
# list1=[]
# list2=[]
# for i in range(n1):
#     num1=int(input(f"Enter your {i+1} number:"))
#     list1.append(num1)
# for j in range(n2):
#     num2=int(input(f"Enter your {j+1} number:"))
#     list2.append(num2)
# list1.extend(list2)
# print(list1)

#11. Count a Value
# n=int(input("How many Numbers DO You Want:"))
# my_list=[]
# for i in range(n):
#     num=int(input(f"Enter Your {i+1} Number: "))
#     my_list.append(num)
# print(my_list)
# target=int(input("Enter Your Target Number:"))
# count=my_list.count(target)
# print(count)

#12. Sort Numbers
# n=int(input("How many Numbers DO You Want:"))
# my_list=[]
# for i in range(n):
#     num=int(input(f"Enter Your {i+1} Number: "))
#     my_list.append(num)
# my_list.sort()
# print(my_list)

#13. Read a Nested List
# r=int(input("Enter Your Row Number:"))
# c=int(input("Enter Your Colomn Number:"))
# my_list=[]
# for i in range(1,r+1):
#     row=[]
#     for j in range(1,c+1):
#         num=int(input(f"Enter Your {j} Number:"))
#         row.append(num)
#     my_list.append(row)
# print(my_list)
# print(my_list[1][0])

#14
# r=int(input("Enter Your Row Number:"))
# c=int(input("Enter Your Column Number:"))
# my_list=[]
# for i in range(1,r+1):
#     row=[]
#     for j in range(1,c+1):
#         num=int(input(f"Enter Your {j} Number:"))
#         row.append(num)
#     my_list.append(row)
# print(my_list)

# for k in range(r):
#     total = 0
#     for l in range(c):
#         total += my_list[k][l]
#     print(f"Row {k+1} Sum: {total}")


# #15
# r=int(input("Enter Your Row Number:"))
# c=int(input("Enter Your Column Number:"))
# my_list1=[]
# for i in range(1,r+1):
#     matrix1=[]
#     for j in range(1,c+1):
#         num=int(input(f"Enter Your {j} Number in matrix1:"))
#         matrix1.append(num)
#     my_list1.append(matrix1)
# print(my_list1)
# my_list2=[]
# for p in range(1,r+1):
#     matrix2=[]
#     for q in range(1,c+1):
#         num=int(input(f"Enter Your {q} Number in matrix2:"))
#         matrix2.append(num)
#     my_list2.append(matrix2)
# print(my_list2)

# result=[]
# for k in range(r):
#     total = []
#     for l in range(c):
#         total.append(my_list1[k][l]+my_list2[k][l])
#     # print(f"Row {k+1} Sum: {total}")
#     result.append(total)
# print("Sum Matrix:",result)

