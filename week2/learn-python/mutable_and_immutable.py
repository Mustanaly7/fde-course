# Question 1 --- Predict the output (examples 1 and 2)
# ---output [ lahore ] ['new', 'vip']

# city = " lahore "
# city.strip()
# tags = ["new"]
# tags.append("vip")
# print(f"[{city}]", tags)

# Question 2 ---Same object or new one? (example 3)
# False True False

# name = "Noor"
# before = id(name)
# name += " Foods"
# print(id(name) == before)

# items = ["rice"]
# before = id(items)
# items += ["oil"]
# print(id(items) == before)

# items = items + ["sugar"]
# print(id(items) == before)

# Question 3 --- Stock by branch (examples 4 and 9)

# stock = {
#     ("Karachi", "Clifton"): 12,
#     ("Karachi", "Saddar"): 30,
#     ("Lahore", "Gulberg"): 18,
# }

# stock[("Lahore", "DHA")] = 25
# totalStockKarachi = 0
# for key, value in stock.items():
#     if key[0] == "Karachi":
#         totalStockKarachi += value
#         key[0] = "multan"

# print(totalStockKarachi)

# Question 4 ----  One template, two orders (example 5)
# --- 12800 12800 12800
# template = {"status": "pending", "total": 0}

# order_a = template
# order_a = template.copy()
# order_a["total"] = 4500

# order_b = template
# order_b = template.copy()
# order_b["total"] = 12800

# print(order_a["total"], order_b["total"], template["total"])

# Question 5 --- A safe discount (example 6)

# def apply_discount(prices, rate):
#     discount = 1 - rate
#     for i in range(len(prices)):
#         prices[i]  = prices[i] * discount

#     return prices


# prices = [1000, 2500, 400]
# print(prices)
# afterDiscount = apply_discount(prices, 0.10)
# print(afterDiscount)

# Question 6 --- A branch copy (example 7)
# from copy import deepcopy

# customer = {
#     "name": "Noor Foods",
#     "address": {"city": "Karachi", "area": "Clifton"},
#     "tags": ["wholesale"],
# }

# branch = deepcopy(customer)
# # branch = customer.copy()
# branch["name"] = "Noor Foods Lahore"
# branch["address"]["city"] = "Lahore"
# branch["tags"].append("new")
# print(customer)

# Question 7 ---- Fix the bug (example 8)
# def log_event(event, log=None):
#     if log is None:
#         log = []
#         log.append(event)
#     return log


# print(log_event("order created"))
# print(log_event("payment received"))