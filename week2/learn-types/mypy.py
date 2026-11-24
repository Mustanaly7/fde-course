# Practice: checking types with mypy

# 1. Three mistakes.

# def average(totals: list[int]) -> float:
#     return sum(totals) / len(totals)


# def find_phone(phones: dict[str, str], customer: str) -> str | None:
#     return phones.get(customer)


# phones: dict[str, str] = {"Noor Foods": "0300-1234567"}
# phone = find_phone(phones, "Noor Foods")
# if phone is not None:
#     print(phone.strip())

# count: int = 5

# 2. Your earlier code.

# def clean_email(email: str) -> str:
#     return email.strip().lower()


# def apply_discount(prices: list[float], rate: float) -> list[float]:
#     discounted_prices = []

#     for price in prices:
#         discounted_prices.append(price * (1 - rate))

#     return discounted_prices

# 3 3. Hiding the problem
# def get_age(name: str) -> int | None:
#     if name == "Ali":
#         return 20
#     return None

# # print(get_age("musa"))