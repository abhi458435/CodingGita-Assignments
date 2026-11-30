import math
#Section A-Basic Function Practice
# Q1. Display a Welcome Message
# def display_welcome():
#     print("=================================")
#     print(f"Welcome to Python Programming\nLet's learn Functions")
#     print("=================================")
# display_welcome()
# display_welcome()
# display_welcome()

# #Q2. Student Introduction Card
# def display_student_card(name, age, course):
#     print(f"+--------------------------------+")
#     print(f"|         STUDENT CARD           |")
#     print(f"+--------------------------------+")
#     print(f"|         Name   :{name:<15}|") #center
#     print(f"|         Age    :{age:<15}|") # left
#     print(f"|         Course :{course:<15}|") #right
#     print(f"+--------------------------------+")
# display_student_card("Rahul", 18, "B.Tech")
# display_student_card("Priya", 19, "B.Sc")
# Q3. Square, Cube, and Double
# def calculate_square(num):
#     print("Square:",num**2)

# def calculate_cube(num):
#     print("Cube:",num**3)
# def calculate_double(num):
#     print("Double:",num*2)
# calculate_square(4)
# calculate_cube(4)
# calculate_double(4)

#Q4. Simple Interest Calculator
# def calculate_simple_interest(principal, rate, time):
#     si=(principal*rate*time)/100
#     amount=si+principal
#     print("Principal:",principal)
#     print("Rate:",rate,"%")
#     print("Time:",time,"years")
#     print("Simple Interest:",si)
#     print("Total Amount:",amount)
# calculate_simple_interest(5000, 5, 2)

#Q5. Even or Odd Checker
# def check_even_odd(number):
#     if(number%2==0):
#         print(number,"is an Even number")
#     else:
#         print(number,"is an Odd number")
# check_even_odd(12)
# check_even_odd(7)
# check_even_odd(0)
# check_even_odd(-5)

# Section B — Parameters, Arguments, and Return Values
#Q6. Find the Larger Number
# def find_largest(number_1,number_2):
#     if(number_1>number_2):
#         result=number_1
#     else:
#         result=number_2
#     print("Largest Number:",result)
    
# find_largest(25,40)
# find_largest(90,15)
# find_largest(12,12)
# find_largest(-5,-2)

#Q7. Temperature Converter
# def celsius_to_fahrenheit(celsius):
#     f=((9/5)*celsius+32)
#     print(f)
# def fahrenheit_to_celsius(farenheight):
#     c=(5/9)*(farenheight-32)
#     print(c)
# celsius_to_fahrenheit(0)
# fahrenheit_to_celsius(98.6)

# Q8. Understand the Difference Between print() and return
# def calculate_sum_1(a, b):
#     print(a + b)


# def calculate_sum_2(a, b):
#     return a + b
# calculate_sum_1(10,20)
# calculate_sum_2(10,20)

#Q9. Total Marks and Percentage
# def calculate_result(mark_1, mark_2, mark_3, mark_4, mark_5):
#     total=mark_1+mark_2+mark_3+mark_4+mark_5
#     percentage=((total)/5)
#     print("Total Marks:",total)
#     print("Percentage:",percentage,"%")
# calculate_result(75,80,65,90,70)

#Q10. Rectangle Area and Perimeter
# def rectangle_details(length, breadth):
#     area=length*breadth
#     perimeter=2*(length+breadth)
#     print("Area:",area)
#     print("Perimeter:",perimeter)
# rectangle_details(10,5)


# Section C — Default and Keyword Arguments

# Q11. Personalized Greeting
# def greet_user(name,message):
#     print("Hello",name)
#     print(message)
# greet_user("Rahul!","Good Morning!")
# greet_user("Priya!","Good Morning")
# greet_user("Aman!","Keep Learning!")

# Q12. Electricity Bill Calculator
# def calculate_electricity_bill(units, rate=7):
#     return units*rate
# print(f"Bill 1:{calculate_electricity_bill(100)}")


# def calculate_electricity_bill(units, rate=7):
#     bill=units*rate
#     return bill
# print(f"Bill 1:{calculate_electricity_bill(100)}")
# print(f"Bill 1:{calculate_electricity_bill(100,8)}")
# print(f"Bill 1:{calculate_electricity_bill(rate=6, units=100)}")

#Q13. Employee Salary Calculator
# def calculate_salary(basic_salary, bonus=2000, deduction=500):
#   final_salary=basic_salary+bonus-deduction
#   return final_salary
# print(f"Calculated Salary:{calculate_salary(25000)}")
# print(f"Calculated Salary:{calculate_salary(25000,3000)}")
# print(f"Calculated Salary:{calculate_salary(25000,3000,1000)}")
# print(f"Calculated Salary:{calculate_salary(basic_salary=25000,deduction=800,bonus=4000)}")

# Section D — Applying Functions with Previously Learned Topics
#Q14.Number Digit Counter
# def count_digits(number):
#    count=0
#    while number>0:
#       number=number//10
#       count+=1
#    return count
# print(count_digits(7))
# print(count_digits(12345))

# Q15. Sum of Digits
# def sum_of_digits(number):
#     sum=0
#     while number>0:
#         x=number%10
#         number//=10
#         sum+=x
#     return sum
# print(sum_of_digits(123))
# print(sum_of_digits(482))


# Q16. Reverse a Number
# def reverse_number(number):
#     reverse=0
#     while number>0:
#         x=number%10
#         number=number//10
#         reverse=reverse*10+x
#     return reverse
# print(f"Reversed number : {reverse_number(4826)}")

# Q17. Palindrome Number Checker
# def is_palindrome(number):
#     original=number
#     reverse=0
#     while number>0:
#         x=number%10
#         number=number//10
#         reverse=reverse*10+x
#     return reverse==original
    
# print(is_palindrome(121))
# print(is_palindrome(345))

# Q18. Prime Number Checker
# def is_prime(num):
 
#   for i in range(2,num):
#     if(num%i==0):
#       print("Co-Prime")
#       break
#   else:
#       print("Prime")
# is_prime(17)
      
      
# def is_prime(num):
#   count=0
#   for i in range(1,num+1):
#     if(num%2==0):
#       count+=1
#   return count
# prime_no=is_prime(2)
# if(prime_no==2):
#   print("Prime")
# else:
#   print("Co-Prime")

# Q19. Display Prime Numbers in a Range



#Q20. Student Result Report
# def display_student_report(name, mark_1, mark_2, mark_3):
#     calculate_marks=mark_1+mark_2+mark_3
#     print("============================")
#     print("      Student Report         ")
#     print("============================")
#     print(f"Name       :{name}")
#     print(f"Subject 1  :{mark_1:<17}")
#     print(f"Subject 2  :{mark_2:<17}")
#     print(f"Subject 3  :{mark_3:<17}")
#     print("-----------------------------")
#     print("Total:",calculate_marks)
#     percentage=(calculate_marks*100)/300
#     print("Percentage:",percentage)
#     print("Result: Pass")
#     print("=============================")
# display_student_report("Abhishek",75,80,65)

  
