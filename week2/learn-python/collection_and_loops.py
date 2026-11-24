# Practice: splitting and joining text
# 1. Reading a line

# line = "A102,Karachi Crafts,12800,pending"
# cleaned = line.split(",")
# city = cleaned[1]
# total = int(cleaned[2])
# print(f"{city} owes Rs {total:,}")

# 2. Cleaning a tag list.

# items = "rice, oil ,sugar "
# newItems = items.split(",")
# list = []
# for item in newItems:
#     list.append(item.strip())


# print(" | ".join(list))

# 3. Showing a sum.

# totals = [4500, 12800, 2300]

# strTotals = []
# total = 0
# for number in totals:
#     strTotals.append(str(number))
#     total += number

# print(f"{' + '.join(strTotals)} = {total}")

# Practice: sorting
# 1. Predict the output. None, ['Amna', 'Bilal', 'Noor']

# names = ["Noor", "Bilal", "Amna"]
# result = sorted(names)
# print(result)
# print(names)

# 2. Best three days

# sales = [18500, 22300, 19800, 25400, 31200]
# sortedSales = sorted(sales.copy())
# sortedSales.reverse()

# newList = sortedSales[0:3]
# print(f"Result: {newList}")
# print(f"Sales: {sales}")

# 3. Capital letters first.
# print(sorted(["noor", "Bilal", "amna"]))
# print(sorted(["noor", "Bilal", "amna"], key=str.lower))

# Practice: looping over collections
# 1. Total stock.
# 2. Low stock.

# stock = {"pens": 120, "notebooks": 45, "staplers": 8}
# total = 0
# total = sum(stock.values())

# for value in stock.values():
#     total = sum(stock[value])

# for key, value in stock.items():
#     if value < 50:
#         print(f"Low Stock: {key} ({value})")

# print(total)

# 3. Orders by customer
# orders = {
#     "Noor Foods": [4500, 2300],
#     "Bilal Traders": [7600],
#     "Karachi Crafts": [12800, 3900],
# }
# total = 0
# for key, value in orders.items():
#     print(f"{key}: {len(value)} order(s), Rs {sum(value):,}")

# Practice: cleaning messy records

# A support inbox exported these tickets:

# raw_tickets = [
#     {"title": " refund not received ", "priority": "High", "open": 1},
#     {"title": "late delivery", "priority": " urgent ", "open": 0},
#     {"title": "WRONG ITEM SENT", "priority": "MEDIUM", "open": 1},
#     {"title": "Late delivery ", "priority": "low", "open": 1},
# ]


# def clean_tickets(raw_tickets):
#     list = []
#     for ticket in raw_tickets:
#         list.append(
#             {
#                 "title": ticket["title"].strip().capitalize(),
#                 "priority": ticket["priority"].strip().lower(),
#                 "open": bool(ticket["open"]),
#             }
#         )
#     return list


# cleaned_tickets = clean_tickets(raw_tickets)
# OpenTicket = 0
# Customer = set()
# Priorities = []
# for ticket in cleaned_tickets:
#     Customer.add(ticket['title'])
#     Priorities.append(ticket["priority"])
#     if ticket["open"] == True:
#         OpenTicket += 1

# print(f"Open tickets: {OpenTicket}")
# print(f"Different titles: {len(Customer)}")
# print(f"Priorities: {sorted(Priorities)}")

# print(raw_tickets)