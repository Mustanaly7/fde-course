# Practice: classes and objects
# 1. A Student class

# class Student:
#     def __init__(self, name, score):
#         self.name = name
#         self.score = score

#     def is_passing(self):
#         return self.score >= 50

# s1 = Student("Amna", 72)
# s2 = Student("Bilal", 41)
# s3 = Student("Musta", 50)

# print(s1.name, s1.is_passing())
# print(s2.name, s2.is_passing())
# print(s3.name, s3.is_passing())

# 2. Predict the output
# Noor Foods: Rs 4500
# Bilal Traders: PKR 12800
# Noor Foods: PKR 4500

# class Order:
#     currency = "Rs"

#     def __init__(self, customer, total):
#         self.customer = customer
#         self.total = total

#     def label(self):
#         return f"{self.customer}: {self.currency} {self.total}"


# a = Order("Noor Foods", 4500)
# b = Order("Bilal Traders", 12800)

# print(a.label())
# Order.currency = "PKR"
# print(b.label())
# print(a.label())

# Question 3
# 3. Payments with a rule

# class Order:
#     def __init__(self, customer, total):
#         self.customer = customer
#         self.total = total
#         self.paid = 0
#         self.amount = 0

#     def remaining(self):
#         return self.total - self.paid

#     def is_paid(self):
#         return self.remaining() == 0

#     def pay(self, amount):
#         if amount > self.remaining():
#             raise ValueError(f"{self.customer} owes Rs {self.remaining()}, can't pay Rs {amount}")
#         self.paid += amount

# order1 = Order("Noor Foods", 4500)

# order1.pay(2000)
# print(order1.remaining())

# order1.pay(2500)
# print(order1.is_paid())

# order1.pay(100)
