# Question 1 ---A Product Record----

# prices = [850, 1200, 400]

# print(f"Last Price: {prices[2]}")
# print(f"Total Price: {sum(prices)}")

# Product = {"name":"Mustansir", "price": 1500, "in_stock":False}
# print(Product['name'])

# Question 2 ---A week of sales----

# DailySales = [18500, 22300, 19800, 25400, 31200, 42800, 38600]

# weeklyTotal = sum(DailySales)

# dailyAverage = weeklyTotal // 7

# print(f"Monday's Sales: Rs {DailySales[0]:,}")
# print(f"Sunday's Sales: Rs {DailySales[6]:,}")
# print(f"Weekly Total: Rs {weeklyTotal:,}")
# print(f"Daily Average: Rs {dailyAverage:,}")
# print(f"Best Day (Saturday) Sales: Rs {max(DailySales):,}")
# print(f"Worst Day (Monday) Sales: Rs {min(DailySales):,}")

# Question 3 ---Stock Levels----

# stockCounts = {"pens": 120,
#                "notebooks": 45,
#                "staplers": 8}

# stockCounts["markers"] = 60

# soldNoteBooks = 30

# stockCounts['notebooks'] -= soldNoteBooks

# print(f"Notebooks Remaining: {stockCounts['notebooks']}")
# print(f"Products Count: {len(stockCounts)}")
# print(stockCounts)

# Question 4 ---A list of orders----

# discount = 500
# orders = [
#           {"id": "A101", "customer": "Musta", "total": 1300},
#           {"id": "A102", "customer": "Meesam", "total": 1400},
#           {"id": "A103", "customer": "Mozam", "total": 1160}
#           ]
# orders.append({"id": "A104", "customer": "Zeeshan", "total": 6875})

# print(f"Second Customer: {orders[1]["customer"]}")

# orders[2]["total"] -= discount

# print(f"{len(orders)} orders. {orders[0]['id'], orders[1]['id'], orders[2]['id'], orders[3]['id']}")


# Question 5 ---Customer Profile----

# customer = {
#     "name": "Noor Foods",
#     "address": {"city": "Karachi", "area": "Clifton"},
#     "order_totals": [4500, 12800, 2300]
# }

# print(f"Customer City: {customer['address']['city']}, Orders: {len(customer['order_totals'])}, Total: {sum(customer['order_totals'])}")

# customer["order_totals"].append(6100)
# print(f"Customer City: {customer['address']['city']}, Orders: {len(customer['order_totals'])}, Total: {sum(customer['order_totals'])}")

# print(customer.get("phone", "No Phone Number"))
