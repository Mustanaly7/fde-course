# Practice: type hints

# 1. Add the hints.

# def format_rupees(amount: int) -> str:
#     return f"Rs {amount:,}"


# def is_large(total: int, limit: int = 10000) -> bool:
#     return total >= limit


# def total_sales(sales: list) -> int:
#     return sum(sales)


# print(format_rupees(4780))
# print(is_large(450))
# print(total_sales([122, 547]))

# 2. Read the first line

# def count_by_status(orders: list[dict[str, str]]) -> dict[str, int]: ...
# this takes a list of dict with key and value as string and returns a dict with key as str and value as integer

# def find_order(order_id: str) -> dict[str, str] | None: ...
# this takes a parameter (order_id) as string and returns a dict with key value as string or none

# def warehouse_location(city: str) -> tuple[float, float]: ...
# it returns a tuple with two floating numbers. takes city as a string as parameter

# 3. Finding an order.
# orders = [
#     {"id": "A101", "status": "pending"},
#     {"id": "A102", "status": "delivered"},
# ]

# def find_order(orders: list[dict[str, str]], order_id: str) -> dict[str, str] | None:
#     for order in orders:
#         if order['id'] == order_id:
#             return order
#     return None

# print(find_order(orders, "A101"))
# print(find_order(orders, "A102"))
# print(find_order(orders, "A103"))

