# ---Daily task: Expense loader---

import json

with open("Week1_Questions/files_and_json/expense.json", "r") as file:
    fetchExpenses = json.load(file)

totalPrice = 0
print("Item   | Expense")

for item, expense in fetchExpenses.items():
    print(f"{item} | {expense:,}\n")
    totalPrice += expense

print(f"Total Price: {totalPrice}")
