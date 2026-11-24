# Question 1 ---Free Delivery----

# total = 6200
# city = "Lahore"

# if total >= 5000 and city == 'Lahore':
#     print("You got Free Delivery")
# else:
#     print("Delivery Charges: Rs 350")

# Question 2 ---Grades----

# marks = 63

# if marks >= 80:
#     print("A")
# elif marks >= 65 and marks <= 79:
#     print("B")
# elif marks >= 50 and marks <= 64:
#     print("C")
# else:
#     print("Fail")

# Question 3 ---Stock check----

# stock = 12
# quantity = 5

# if quantity <= 0:
#     print("Invalid Quantity")
# elif quantity > stock:
#     print("Only 12 left in stock")
# elif quantity == 5:
#     print("Confirmed. 7 left after this order.")
# else:
#     print(f"Your Order is confirmed: {quantity}")

# Question 4 ---Shipping rules----

# weight_kg = 6
# order_total = 1000

# city = input("Please Enter your City: \n")
# city = city.strip().title()

# if order_total > 10000:
#     print("Free Shipping.")

# elif city == 'Karachi' or city == 'Islamabad' or city == 'Lahore':
#     if weight_kg <= 5:
#         order_total += 200
#         print(f"Shipping to {city}: Rs {order_total}.")
#     else:
#         order_total += 400
#         print(f"Shipping to {city}: Rs {order_total}.")
# else:
#     if weight_kg <= 5:
#         order_total += 350
#         print(f"Shipping to {city}: Rs {order_total}.")
#     else:
#         order_total += 700
#         print(f"Shipping to {city}: Rs {order_total}.")

# Question 5 ---Ticket triage----

# plan = 'enterprise'
# hours_open = 6
# message = 'I want a REFUND'

# message = message.lower()

# if plan == 'enterprise' and hours_open > 4:
#     print("Urgent")
# elif plan == "pro" and hours_open > 24 or 'refund' in message or 'charged twice' in message:
#     print("High")
# else:
#     print("Normal")

# Yes, the code agrees and order of the checks matters to ensure that important conditions are filtered and rest go to normal
