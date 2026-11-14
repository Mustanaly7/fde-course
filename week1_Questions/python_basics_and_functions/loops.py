# Question 1
# orders = [
#     {"id": "A101", "total": 4500, "status": "delivered"},
#     {"id": "A102", "total": 12800, "status": "pending"},
#     {"id": "A103", "total": 2300, "status": "delivered"},
# ]

# deliveredTotal = 0

# for order in orders:
#     if order["status"] == "delivered":
#         deliveredTotal += order['total']

# print(f"Delivered Revenue: Rs {deliveredTotal:,}")

# Question 2

# prices = [850, 1200, 400, 3100, 650]

# itemCount = 1 
# itemsOver1000 = 0
# for price in prices:
#     print(f"Item {itemCount}: Rs {price:,}")
#     itemCount += 1
#     if price > 1000:
#         itemsOver1000 += 1

# print(f"Total Price: {sum(prices)}, Items over 1000: {itemsOver1000}")

# Question3

# orders = [
#     {"id": "A101", "total": 4500, "status": "delivered"},
#     {"id": "A102", "total": 12800, "status": "pending"},
#     {"id": "A103", "total": 2300, "status": "delivered"},
# ]

# biggestSoFar = orders[0]

# for order in orders:
#     if order['total'] > biggestSoFar['total']:
#         biggestSoFar = order

# print(f"Biggest Order: {biggestSoFar['id']} Rs({biggestSoFar['total']:,})")

# Question 4

# orders = [
#     {"customer": "Noor Foods", "total": 4500},
#     {"customer": "Karachi Crafts", "total": 12800},
#     {"customer": "Noor Foods", "total": 2300},
#     {"customer": "Bilal Traders", "total": 7600},
#     {"customer": "Karachi Crafts", "total": 3900},
#     {"customer": "Noor Foods", "total": 6100},
# ]

# customerTotals = {}

# for order in orders:
#     customerName = order['customer']

#     if customerName in customerTotals:
#         customerTotals[customerName] += order['total']
#     else:
#         customerTotals[customerName] = order['total'] 

# for customer, total in customerTotals.items():
#     print(f"{customer} Total Spend: Rs {total:,}")

# Question 5
# inventory = [
#     {"name": "Notebook", "stock": 8, "reorder_level": 15, "unit_cost": 90},
#     {"name": "Pen", "stock": 140, "reorder_level": 50, "unit_cost": 25},
#     {"name": "Stapler", "stock": 2, "reorder_level": 5, "unit_cost": 650},
#     {"name": "Marker", "stock": 30, "reorder_level": 30, "unit_cost": 120},
#     {"name": "Folder", "stock": 11, "reorder_level": 20, "unit_cost": 60},
# ]

# totalCost = 0

# for items in inventory:
#     if items['stock'] < items['reorder_level']:
#         itemsNeededToReOrder = (2 * items['reorder_level']) - items['stock']
#         costToReOrder = itemsNeededToReOrder * items['unit_cost']
#         print(f"Reorder {itemsNeededToReOrder} x {items['name']} (Rs {costToReOrder:,})")
#         totalCost += costToReOrder
#     else:
#         print("All Stock OK") 
          
# print(f"Total Cost (expected: Rs {totalCost:,})") 