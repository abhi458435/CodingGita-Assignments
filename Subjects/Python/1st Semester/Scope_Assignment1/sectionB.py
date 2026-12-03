#Q19. Personal Greeting Function
# def greet_student():
#     student_name="Rahul"
#     print(f"Welcome to Python,{student_name}!")
# greet_student()
# greet_student()

#Q20. Simple Calculator Using Functions
# def addition(num1,num2):
#     return num1+num2
# print(addition(5,6))

# def difference(num1,num2):
#     return num1-num2
# print(difference(10,5))


# def product(num1,num2):
#     return num1*num2
# print(product(10,5))


# def division(num1,num2):
#     return num1//num2
# print(division(10,5))

#Q21. Student Marks and Result Display
# def display_result(student_name,marks):
#     percentage=(marks/100)*100
#     print(f"Student Name :{student_name}")
#     print(f"Marks: {marks}")
#     print(f"Percentage: {percentage} %")
# display_result("Abhishek",85)
    
#Q22. Counter Using a Global Variable
# visitor_count=0
# def record_visit():
#     global visitor_count
#     visitor_count+=1
#     print(visitor_count)
# record_visit()
# record_visit()
# record_visit()
# record_visit()
# record_visit()

#Q23. Shopping Cart Total Using a Global Variable
# total_amount=0
# def add_item(price):
#     global total_amount
#     total_amount+=price
#     # print("Updated Total:",total_amount)
# add_item(100)
# add_item(150)
# add_item(50)
# add_item(250)
# print("Final Bill:", total_amount)

# Q24. Temperature Conversion Functions
# def celsius_to_fahrenheit(temp):
#    c=(9/5)*temp+32
#    print(f"Temperature : {round(c,2)} % ")
# celsius_to_fahrenheit(37)

# def fahrenheit_to_celsius(temp):
#    f=(5/9)*(temp-32)
#    print(f"Temperature : {round(f,2)} % ")
# fahrenheit_to_celsius(98)

#Q25. Find the Largest of Three Numbers Using a Function
# def find_largest(a,b,c):
#     if(a>b and a>c):
#         print("Larger:",a)
#     if(b>a and b>c):
#         print("Larger:",b)
#     if(c>a and c>b):
#         print("Larger:",c)
# find_largest(-99,-105,7)

#Q26. Employee Salary Calculator
# basic_salary=50000
# def calculate_salary(basic_salary,name):
#     hra=(basic_salary*20)/100
#     travel_allowance=(basic_salary*10)/100
#     gross_salary=basic_salary+hra+travel_allowance
#     print(f"Name:{name}")
#     print(f"HRA:{hra}")
#     print(f"Travel Allowance :{travel_allowance}")
#     print(f"Gross Salary:{gross_salary}")
#     print(f"-------------------------")
# calculate_salary(50000,"Ramesh")
# calculate_salary(70000,"Mahesh")
# calculate_salary(80000,"Suresh")

#Q27. Exam Attempt Tracker
# attempt_count=0
# def record_attempt():
#     global attempt_count
#     attempt_count+=1
#     return attempt_count
# print(record_attempt())
# print(record_attempt())
# print(record_attempt())
# print(record_attempt())

#Q28. Login System with a Nested Function
# def login_system(username, password):

#     def check_credentials(username, password):
#         if username == "abhi@4507" and password == "kumar@123":
#             return True
#         return False

#     if check_credentials(username, password):
#         print("Login Successful")
#     else:
#         print("Invalid username or password")


# login_system("abhi@4507", "kumar@123")


#Q29. Bank Account with a Nested Function

# def bank_account():
#     balance=5000
#     def show_balance():
#      show_balance()
#     def deposit(amount):
#        nonlocal balance
#        balance+=amount
#        return balance
#     print(deposit(2000))
#     print(deposit(4000))
# bank_account()
    

#Q30. Bank Deposit and Withdrawal Using nonlocal
# def bank_account():
#     initial_balance=5000
#     def deposit(amount):
#         nonlocal initial_balance
#         initial_balance+=amount
#         return initial_balance
#     print(deposit(3000))
#     print(deposit(5000))
#     def withdraw(amount):
#         nonlocal initial_balance
#         initial_balance-=amount
#         return initial_balance
#     print(withdraw(7000))
# bank_account()


#Q31. Student Performance Analyzer with Nested Functions
# def analyze_student(name, mark1, mark2, mark3):

#     def calculate_total():
#         total = mark1 + mark2 + mark3
#         print("Total Marks:", total)
#         return total

#     def calculate_average():
#         average = (mark1 + mark2 + mark3) / 3
#         print("Average Marks:", average)
#         return average

#     def display_report():
#         print("\n===== STUDENT REPORT =====")
#         print("Name:", name)
#         total = calculate_total()
#         average = calculate_average()
#         print("Total:", total)
#         print("Average:", average)
#         print("==========================")

#     display_report()


# analyze_student("Rahul", 85, 90, 88)
# analyze_student("Priya", 78, 82, 80) 


    

#Q32. Digital Wallet with Nested Functions
# def digital_wallet():
#     initial_wallet_balance=500
#     def add_money(amount):
#      nonlocal initial_wallet_balance
#      initial_wallet_balance+=amount
#      return initial_wallet_balance
#     print(add_money(100))
#     print(add_money(300))
#     def spend_money(amount):
#      nonlocal initial_wallet_balance
#      initial_wallet_balance-=amount
#      return initial_wallet_balance
#     print(spend_money(500))
#     print(spend_money(100))
#     def show_balance():
#      return initial_wallet_balance
#     print(show_balance())
# digital_wallet()


#Q33. Electricity Bill Calculator with Nested Functions
def electricity_bill(unit,rate_per_unit):
    def calculate_charge():
    
     calculate_charge()

    def calculate_surcharge():
     calculate_surcharge()

    def display_bill():
     display_bill()
electricity_bill()
    