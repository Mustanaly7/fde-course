# import json

# APPROVAL_LIMIT = 11000


# def load_expenses(path):
#     with open(path, "r") as file:
#         data = json.load(file)

#     return data


# def category_totals(expenses):
#     itemCategory = {}

#     for expense in expenses:
#         category = expense["category"]
#         amount = expense["amount"]

#         if category in itemCategory:
#             itemCategory[category] += amount
#         else:
#             itemCategory[category] = amount

#     return itemCategory


# def format_rupees(number):
#     return f"{number:,}"


# EXPENSES_FILE = load_expenses("week1_Questions/assignment_1/expenses.json")

# expenseCount = len(EXPENSES_FILE)
# TotalSpend = 0
# ItemCountOverApprovalLimit = 0
# LargestExpense = 0
# ItemName = ""

# for total in EXPENSES_FILE:
#     TotalSpend += total["amount"]

# for largest in EXPENSES_FILE:
#     if LargestExpense < largest["amount"]:
#         LargestExpense = largest["amount"]
#         LargestExpenseItem = largest["item"]

# print("---- Cafe Expense Report ----")

# print(f"Total number of expenses: {expenseCount}")
# print(f"Total expense Spend: {format_rupees(TotalSpend)}")

# print("\nBy Category:")

# for item, cost in category_totals(EXPENSES_FILE).items():
#     print(f"\t{item}\tRs\t{format_rupees(cost)}")

# print(f"\nLargest Expense: {LargestExpenseItem} (Rs {format_rupees(LargestExpense)})")

# ItemsOverLimit: dict[str, int] = {}

# for items in EXPENSES_FILE:
#     if items["amount"] > APPROVAL_LIMIT:
#         ItemName = items["item"]
#         ItemCost = items["amount"]

#         ItemsOverLimit[ItemName] = ItemCost
#         ItemCountOverApprovalLimit += 1

# print(
#     f"\nNeeds Approval (over Rs {format_rupees(APPROVAL_LIMIT)}): {ItemCountOverApprovalLimit}"
# )

# for item, cost in ItemsOverLimit.items():
#     print(f" - {item}: Rs {format_rupees(cost)}")

# summary = {}
# summary['expense_count'] = expenseCount
# summary['total'] = TotalSpend
# summary['by_category'] = category_totals(EXPENSES_FILE)

# with open("week1_Questions/assignment_1/summary.json", "w") as file:
#     json.dump(summary, file, indent=4)
