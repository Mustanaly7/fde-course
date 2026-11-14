#  Reading and writing files

# Question 1 ---A shopping list---

# with open("Week1_Questions/files_and_json/shopping.txt", "w") as file:
#     file.write("Rice\n")
#     file.write("Oil\n")
#     file.write("Tea\n")
#     file.write("Flour\n")

# itemCount = 1
# result = ""

# with open("Week1_Questions/files_and_json/shopping.txt") as file:
#     for line in file:
#         result += f"{itemCount}. {line.strip()}"

#         if itemCount < 4:
#             result += ", "

#         itemCount += 1

# print(result)

# Question 2 --- Append, don't erase---


# def add_note(text):
#     with open("Week1_Questions/files_and_json/log.txt", "a") as file:
#     with open("Week1_Questions/files_and_json/log.txt", "w") as file:
#         file.write(text)

# add_note("This is the 1st Append\n")
# add_note("This is the 2nd Append\n")
# add_note("This is the 3rd Append\n")

# Question 3 ---A week of sales---

# numbersList = []
# with open("Week1_Questions/files_and_json/sales.txt") as file:
#     for numbers in file:
#         numbersList.append(int(numbers))

# print(f"Weekly Total: {sum(numbersList)}")
# print(f"Daily Average: {sum(numbersList) // len(numbersList)}")

# Question 4 ---Comma-separated orders---

# orders = []
# with open("Week1_Questions/files_and_json/orders.txt") as file:
#     for line in file:
#         line = line.strip()

#         if not line:
#             continue
#         data = line.split(",")

#         order_id = data[0]
#         customer = data[1]
#         total = int(data[2])
#         status = data[3]

#         order = {"id": order_id, "customer": customer, "total": total, "status": status}

#         orders.append(order)

# total = 0
# itemCount = 0
# itemStatus = ""
# for items in orders:
#     if items["status"] == "delivered":
#         total += items["total"]
#         itemCount += 1
#         itemStatus = items["status"]

# print(f"{itemCount} {itemStatus} orders, Rs {total:,}")

# Question 5 ---Write a report--- ---for this code to run, uncomment Question 4 code as well---

# customer_totals = {}

# for items in orders:
#     if items['status'] != 'cancelled':

#         customer = items['customer']
#         amount = items['total']

#         if customer in customer_totals:
#             customer_totals[customer] += amount
#         else:
#             customer_totals[customer] = amount

# grand_total = 0

# with open("Week1_Questions/files_and_json/report.txt", "w") as file:

#     file.write("Order report\n")

#     for customer, amount in customer_totals.items():
#         file.write(f"{customer}: Rs {amount:,}\n")
#         grand_total += amount

#     file.write(f"Total: Rs {grand_total:,}\n")
