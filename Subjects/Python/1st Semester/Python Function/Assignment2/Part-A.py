#Section-1
#Q1. Function Call with Two Arguments
# def show_details(name, age):
#     print("Name:", name)
#     print("Age:", age)


# show_details("Riya", 19)
# show_details("Aman", 20)

#Q2. Returning a Value
# def calculate_sum(a, b):
#     return a + b


# answer = calculate_sum(12, 8)
# print("Answer:", answer)
# print(calculate_sum(5, 7))

#Q3. Return Does Not Mean Print
# def multiply(a, b):
#     result = a * b
#     return result


# multiply(4, 5)
# print("Function completed")

#Q4. Using a Returned Value in Another Calculation
# def square(number):
#     return number * number


# result = square(5)
# final_result = result + 10

# print(result)
# print(final_result)

#Q5. Returning Multiple Values
# def calculate(number):
#     return number + 5, number * 2


# first, second = calculate(10)

# print(first)
# print(second)
# print(first + second)

#Section 2 — Returning Values and Reusing Them

#Q6. Calling a Function More Than Once
# def get_price(price, quantity):
#     return price * quantity


# bill_1 = get_price(50, 3)
# bill_2 = get_price(20, 4)

# print("Bill 1:", bill_1)
# print("Bill 2:", bill_2)
# print("Total:", bill_1 + bill_2)

#Q7. Function Call Inside Another Function Call
# def add(a, b):
#     return a + b


# def double(number):
#     return number * 2


# answer = double(add(5, 3))
# print(answer)

#Q8. Returning Two Calculated Value
# def rectangle(length, breadth):
#     area = length * breadth
#     perimeter = 2 * (length + breadth)
#     return area, perimeter


# a, p = rectangle(6, 4)

# print("Area:", a)
# print("Perimeter:", p)

#Q9. Using the Same Returned Value Twice
# def get_discount(price):
#     return price * 10 / 100


# discount = get_discount(500)
# final_price = 500 - discount

# print("Discount:", discount)
# print("Final price:", final_price)
# print("Double discount:", discount * 2)

#Q10. Difference Between Print and Return
# def first_function(number):
#     print(number * 2)


# def second_function(number):
#     return number * 2


# result_1 = first_function(6)
# result_2 = second_function(6)

# print("First result:", result_1)
# print("Second result:", result_2)

#Section 3 — Default Arguments
# Q11. Using a Default Argument
# def greet(name, message="Welcome"):
#     print(message, name)


# greet("Rohan")
# greet("Meera", "Good Morning")

#Q12. Default Value Is Used Only When an Argument Is Not Supplied
# def calculate_bill(units, rate=5):
#     return units * rate


# print(calculate_bill(10))
# print(calculate_bill(10, 8))
# print(calculate_bill(5))

#Q13. Multiple Default Parameters
# def calculate_salary(basic, bonus=1000, deduction=500):
#     return basic + bonus - deduction


# print(calculate_salary(20000))
# print(calculate_salary(20000, 3000))
# print(calculate_salary(20000, 3000, 1000))

#Q14. Default Parameter and Returned Value
# def calculate_total(price, quantity=2):
#     total = price * quantity
#     return total


# amount = calculate_total(150)
# print(amount)

# amount = calculate_total(150, 4)
# print(amount)

#15. Default Parameters with a String
# def make_message(name, course="Python", institute="ABC College"):
#     return name + " is learning " + course + " at " + institute


# print(make_message("Asha"))
# print(make_message("Kabir", "Java"))
# print(make_message("Neha", "C++", "XYZ Institute"))

#Section 4 — Keyword Arguments
# def student(name, age, course):
#     print(name)
#     print(age)
#     print(course)


# student(age=18, course="B.Tech", name="Arjun")

#Q17. Keyword Arguments in a Different Order
# def calculate(a, b, c):
#     return a + b * c


# print(calculate(c=4, a=2, b=3))
# print(calculate(b=5, c=2, a=10))

#Q18. Keyword Arguments with Return Values
# def calculate_amount(price, quantity, discount):
#     total = price * quantity
#     return total - discount


# amount = calculate_amount(discount=50, quantity=3, price=200)
# print("Payable amount:", amount)

# Section 5 — Combining Positional, Keyword, and Default Arguments
# Q19. Positional Arguments with a Default Parameter
# def order(item, quantity=1, price=100):
#     return quantity * price


# print(order("Pen"))
# print(order("Notebook", 3))
# print(order("Bag", 2, 500))

#Q20. Positional and Keyword Arguments Together
# def introduce(name, age, city):
#     print(name, "is", age, "years old and lives in", city)


# introduce("Rahul", city="Ahmedabad", age=19)




