# Question 1 ---Formating Rupees----

# def format_rupees(amount):
#     return f"Rs {amount:,}"

# customer = "Noor Foods"
# amount = 11520

# print(f"{customer} owes {format_rupees(amount)}")

# Question 2 ---Return or Print?----

# def add_tax(subtotal, rate = 0.18):
#    return subtotal + (subtotal * rate)

# def print_add_tax(subtotal, rate = 0.18):
#    print(subtotal + (subtotal * rate))

# print(add_tax(4560))
# tax = print_add_tax(7200, 0.06)

# print(tax)

# Question 3 ---Shipping as a Function----

# def shipping_charge(weight_kg, city, order_total):
#     FormatCity = city.strip().title()

#     if order_total > 10000:
#         print("Free Shipping.")
#     elif FormatCity == 'Karachi' or FormatCity == 'Lahore' or FormatCity == 'Islamabad':
#         if weight_kg > 0 and weight_kg <= 5:
#             return 200
#         elif weight_kg > 5 and weight_kg <= 40:
#             return 400
#         else:
#             return 0
#     else:
#         if weight_kg > 0 and weight_kg <= 5:
#             return 350
#         elif weight_kg > 5 and weight_kg <= 40:
#             return 700
#         else:
#             return 0

# city = " gilGit          "
# weight = 40
# order_total = 17000

# if order_total >= 10000:
#     print(f"Shipping to {city.strip().title()}: {shipping_charge(weight, city, order_total)}")
# else:
#     print(f"Shipping to {city.strip().title()}: {shipping_charge(weight, city, order_total)}")

# Question 4 ---Total by status---

# orders = [
#     {"id": "A101", "total": 4500, "status": "delivered"},
#     {"id": "A102", "total": 12800, "status": "pending"},
#     {"id": "A103", "total": 2300, "status": "delivered"},
# ]


# def total_by_status(orders, status):
#     total = 0
#     for order in orders:
#         if status == order["status"]:
#             total += order["total"]

#     return total


# print(f"Deliverd: {total_by_status(orders, 'delivered')}")
# print(f"Pending: {total_by_status(orders, 'pending')}")
# print(f"Cancelled: {total_by_status(orders, 'cancelled')}")

# Question 5 ---Refactor the reorder report---

# inventory = [
#     {"name": "Notebook", "stock": 8, "reorder_level": 15, "unit_cost": 90},
#     {"name": "Pen", "stock": 140, "reorder_level": 50, "unit_cost": 25},
#     {"name": "Stapler", "stock": 2, "reorder_level": 5, "unit_cost": 650},
#     {"name": "Marker", "stock": 30, "reorder_level": 30, "unit_cost": 120},
#     {"name": "Folder", "stock": 11, "reorder_level": 20, "unit_cost": 60},
# ]

# def needs_reorder(product):
#     return product['stock'] < product['reorder_level']

# def reorder_quantity(product):
#     return (product['reorder_level'] * 2) - product['stock']

# def reorder_cost(product):
#      return reorder_quantity(product) * product['unit_cost']

# total_cost = 0

# for item in inventory:
#     if needs_reorder(item):
#         quantity = reorder_quantity(item)
#         cost = reorder_cost(item)
#         print(f"Reorder {quantity} x {item['name']} (Rs {cost:,})")

#         total_cost += cost

# if total_cost == 0:
#     print("All stock OK")
# else:
#     print(f"Total cost: Rs {total_cost:,}")