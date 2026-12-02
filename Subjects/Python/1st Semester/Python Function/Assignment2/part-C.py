#Q31. Shopping Bill Calculator
# def calculate_bill(price, quantity):
#     bill=price*quantity
#     return bill
# print("Total Bill:",calculate_bill(50,3))
# print("Total Bill:",calculate_bill(120,2))

#Q32. Convert Minutes into Hours and Minutes
# def convert_time(total_minutes):
#     minutes=int(input("Enter Your Minutes:"))
#     hour=minutes//60
#     leftMinutes=minutes%60
#     return hour,leftMinutes
# hour,lastMinutes=convert_time(135)
# print("Hours:", hour)
# print("Minutes:", lastMinutes)

#Q33. Calculate Total and Average Marks
# def calculate_marks(mark_1, mark_2, mark_3):
#     total=mark_1+mark_2+mark_3
#     average=total/3
#     return total,average
# total,average=calculate_marks(70,80,90)
# print("Total:",total)
# print("Average:",average)

#Q34. Find the Final Price After Discount
# def calculate_final_price(price, discount):
#     discount=(price*discount)/100
#     final_price=price-discount
#     return discount,final_price
# discount,final_price=calculate_final_price(1000,10)

# print("Expected discount:",discount)
# print("Expected Final price:",final_price)

#Q35. Movie Ticket Booking
# def calculate_ticket_price(number_of_tickets,price_per_ticket=200):
#     total=number_of_tickets*price_per_ticket
#     return total
# print("Expected Total:",calculate_ticket_price(2,200))

#Q36. Employee Salary Calculator
# def calculate_salary(basic_salary,bonus=1500,deduction=500):
#     return basic_salary+bonus-deduction
# print("Final Salary:",calculate_salary(20000,1500,500))

#Q37. Student Profile
# def display_profile(name,age,city,course):
#     print(f"--------STUDENT PROFILE--------")
#     print(f"Name   :{name}")
#     print(f"Age   :{age}")
#     print(f"City   :{city}")
#     print(f"Course   :{course}")
#     print(f"--------------------------------")
# display_profile("Riya",18,"Ahmedabad","B.Tech")


#Q38. Mobile Recharge Calculator
# def recharge_details(customer_name, amount,validity=28,data_per_day=1.5):
#     print("Customer:",customer_name)
#     print("Amount:",amount)
#     print("Validity:",validity)
#     print("Data per day:",data_per_day,"GB")
# recharge_details("Rohan",299)

#Q39. Online Order Summary
# def create_order(item_name, quantity, price_per_item=100, delivery_charge=40):
#     item_cost=price_per_item*quantity
#     final_payable_Amount=item_cost+delivery_charge
#     print(f"Item: {item_name}")
#     print(f"Price per item:{price_per_item}")
#     print(f"Delivery Charge :{delivery_charge}")
#     print(f"Item Cost: {item_cost}")
#     print(f"Final Payable Amount: {final_payable_Amount}")
#     return item_cost,final_payable_Amount

# create_order("Pen",5)


#Q40. Calculate Course Fee

def calculate_course_fee(course_name, base_fee, discount=10, registration_charge=500):
    discount_amount = (base_fee * discount) / 100
    fee_after_discount = base_fee - discount_amount
    final_payable_fee = fee_after_discount + registration_charge

    return discount_amount, final_payable_fee


# Using positional arguments only
discount_amt, final_fee = calculate_course_fee("Python", 10000)

print("Course Name: Python")
print("Discount Amount:", discount_amt)
print("Final Payable Fee:", final_fee)

print()

# Using keyword arguments to change default values
discount_amt, final_fee = calculate_course_fee(
    "Data Science",
    20000,
    discount=15,
    registration_charge=1000
)

print("Course Name: Data Science")
print("Discount Amount:", discount_amt)
print("Final Payable Fee:", final_fee)






