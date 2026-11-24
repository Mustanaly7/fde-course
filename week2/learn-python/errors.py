# Practice: catching exceptions

# 1. A safe number


# def to_int(text):
#     try:
#         return int(text)
#     except ValueError:
#         return None


# num1 = to_int(" 7 ")
# print(num1)

# 2. Checking quantities
# inputs = ["12", "abc", "-3", "5", "2.5"]
# total = 0

# for t in inputs:
#     try:
#         n = int(t)
#     except ValueError:
#         print(f"Skipping {t!r}: not a whole number")
#         continue

#     if n <= 0:
#         print(f"Skipping {t!r}: must be more than 0")
#         continue

#     print(f"Quantity: {n}")
#     total += n

# print("Total:", total)

# 3. A missing file

# import json


# def load_orders(path):
#     try:
#         with open(path, "r") as f:
#             return json.load(f)
#     except FileNotFoundError:
#         print(f"Warning: {path} not found, returning empty list")
#         return []


# create orders.json for testing
# with open("orders.json", "w") as f:
#     json.dump([{"item": "pen", "qty": 3}, {"item": "notebook", "qty": 1}], f)

# print(load_orders("week2/learn-python/orders.json"))
# print(load_orders("missing.json"))

# Practice: raising exceptions

# 1. Checking emails.

# def clean_email(email):
#     email =  email.strip().lower()
#     if email == "":
#         raise ValueError("email cannot be blank")
#     if "@" not in email:
#         raise ValueError("email must contain @")
#     return email

# emails = [" AMNA@noorfoods.pk ", "   ", "bilal.traders"]

# for e in emails:
#     try:
#         print(clean_email(e))
#     except ValueError as err:
#         print(f"Skipping {e.strip()!r}: {err}")

# 2. Validating orders
def validate_order(order):
    if "id" not in order:
        raise ValueError("order has no id")

    total = order.get("total")
    if not isinstance(total, (int, float)):
        raise ValueError(f"total must be a number, got {total!r}")
    if total <= 0:
        raise ValueError(f"total must be more than 0, got {total}")

    status = order.get("status")
    if status not in ("pending", "delivered", "cancelled"):
        raise ValueError(
            f"status must be pending, delivered or cancelled, got {status!r}"
        )

    return order


orders = [
    {"id": "A101", "total": 4500, "status": "delivered"},
    {"id": "A102", "total": -200, "status": "pending"},
    {"total": 2300, "status": "delivered"},
    {"id": "A104", "total": "7600", "status": "delivered"},
    {"id": "A105", "total": 3900, "status": "lost"},
    {"id": "A106", "total": 6100, "status": "pending"},
]

for o in orders:
    try:
        validate_order(o)
        print(f"OK: {o['id']}")
    except ValueError as err:
        label = o.get("id", "<no id>")
        print(f"Skipping {label}: {err}")

# Practice: when to raise and when to catch
# 1. Predict the output

print("start")

try:
    total = int("42")
    print("converted")
except ValueError as error:
    print(type(error))

print("done")

# 2. Carry on or stop?
# orders.json doesn't exist the first time the script runs:
# Carry on — this is expected on a fresh install, not an error.

# A customer left the optional phone number field blank:
# Carry on — it's optional, so a blank value is valid, not a problem.

# An invoice total can't be read as a number:
# Stop — bad data would corrupt totals/calculations if processing continued.

# The API key your program needs at startup is missing:
# Stop — the program can't function at all without it, so continuing is pointless.

# 3. Adding information


def load_totals(lines):
    totals = []
    for i, line in enumerate(lines, start=1):
        order_id, total = line.split(",")
        try:
            totals.append(int(total))
        except ValueError:
            raise ValueError(
                f"line {i}: total {total!r} is not a whole number"
            ) from None
    return totals


lines = ["A101,4500", "A102,abc", "A103,2300"]

try:
    print(load_totals(lines))
except ValueError as err:
    print(f"Could not load file: {err}")
