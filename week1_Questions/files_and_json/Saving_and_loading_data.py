# Saving and loading data with JSON

# Question 1 ---Python to JSON---

# import json

# Products = {"name": "Mustansir", "price": 7000, "in_stock": True, "discount": None}
# print(Products)

# print(json.dumps(Products))
# Using json prints this
# {"name": "Mustansir", "price": 7000, "in_stock": true, "discount": null}

# print(json.dumps(Products, indent=2))
# indent 2 prints this:
# {
#   "name": "Mustansir",
#   "price": 7000,
#   "in_stock": true,
#   "discount": null
# }

# Python displays them in single quotes with boolean as True and None in discount
# While JSON.dump() displays them in double quotes with boolean as true and null in discount
# And json.dump() with indent 2 displays it in the same syntax and values as json.dump() but in a readable format

# Question 2 ---JSON to Python---

# import json

# text = '{"name": "Amna Raza", "plan": "pro", "active": true, "tags": ["vip", "lahore"]}'

# print(text[7]) //running this gives TypeError: string indices must be integers, not 'str'//

# fetchData = json.load(text)

# print(f"Name: {fetchData['name']}")
# print(f"Name: {len(fetchData['tags'])}")
# print(f"Name: {type(fetchData['active'])}")

# # Question 3 ---Save in one script, load in another---

# import json

# with open("Week1_Questions/files_and_json/save_orders.json") as file:
#     fetchData = json.load(file)

# totalPrice = 0

# for items in fetchData:
#     totalPrice += items['total']

# print(f"{len(fetchData)} orders: Rs {totalPrice:,}")

# Question 4 ---Keep stock between runs---

# import json

# with open("Week1_Questions/files_and_json/stock.json", "r") as file:
#     Stock = json.load(file)

# notebookSales = 30
# Stock['notebooks'] -= notebookSales

# if "markers" not in Stock:
#     Stock["markers"] = 60

# with open("Week1_Questions/files_and_json/stock.json", "w") as file:
#     json.dump(Stock, file, indent=4)

# Question 5 ---An API-shaped response---

# import json

# with open("Week1_Questions/files_and_json/response.json", "r") as file:
#     fetchResponse = json.load(file)

# CustomerName = fetchResponse['data']['customer']['name']
# City = fetchResponse['data']['customer']['city']
# TotalPrice = 0
# ItemCount = 0
# OrderCount = len(fetchResponse['data']['orders'])

# for order in fetchResponse['data']['orders']:
#     TotalPrice += order['total']
#     ItemCount += len(order['items'])

# print(f"{CustomerName} ({City}): {OrderCount} Orders, {ItemCount} Items, Rs {TotalPrice:,}")

# summary = {}
# summary['customer'] = CustomerName
# summary['order_count'] = OrderCount
# summary['item_count'] = ItemCount
# summary['total_price'] = TotalPrice


# with open("Week1_Questions/files_and_json/summary.json", "w") as file:
#     json.dump(summary, file)
