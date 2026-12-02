#Section A — Predict the Output (Q1–Q18)
#1.
# def show_number():
#     number = 5
#     number = number + 1
#     print(number)

# show_number()
# show_number()

#2.
# number = 100

# def show_number():
#     number = 50
#     print("Inside:", number)

# show_number()
# print("Outside:", number)

#3.
# college = "ABC College"

# def display():
#     print("Welcome to", college)

# display()
# print(college)

#4.
# x = 10
# def demo():
#     print(x)
#     x = 20

# demo() #UnboundLocalEroor:-cannot access local variable x where it is not assosiated with a value

#5.
# x = 10
# def demo():
#     print(x)
#     local_x = 20
#     print(local_x)

# demo()
# print(x)

#6
# score = 15

# def update_score():
#     global score
#     score = score + 5
#     print("Inside:", score)

# update_score()
# print("Outside:", score)

#7
# def first():
#     value = 10
#     print(value)

# def second():
#     value = 25
#     print(value)

# first()
# second()
# first()

#8
# if True:
#     message = "Python is easy"

# print(message)

#9
# for number in range(4):
#     pass

# print(number)

#10
# number = 100
# for number in range(2, 5):
#     pass

# print(number)

#11
# for count in range(0):
#     pass

# print(count)
#loop is not run because starting value 0 and end value bhi 0 hi hogi jisse loop chala hi nahi
#and baad me jab ham count ko print karayenge to count is not defined hi ayega

#12
# count = 1
# while count <= 4:
#     last_value = count * 2
#     count += 1

# print(last_value)

#13
# count = 5

# while count < 5:
#     result = count * 10

# print(result)
# #loop is not run because starting value 5 and end value bhi 5 hi hogi jisse loop chala hi nahi
#and baad me jab ham count ko print karayenge to result is not defined hi ayega

#14
# def calculate():
#     for number in range(3):
#         pass

#     print(number)

# calculate()

#15
# def calculate():
#     result = 25
#     print(result)

# calculate()
# print(result) #result is not defined error come and after calling the function we can't print result

#16
# def outer():
#     number = 40

#     def inner():
#         print(number)

#     inner()

# outer()

#17
# value = 100

# def outer():
#     value = 50

#     def inner():
#         value = 20
#         print("Inner:", value)

#     inner()
#     print("Outer:", value)

# outer()
# print("Global:", value)

#18
# def outer():
#     count = 5

#     def inner():
#         nonlocal count
#         count = count + 3
#         print("Inner:", count)

#     inner()
#     print("Outer:", count)

# outer()

