# from pydantic import BaseModel, Field


# class Product(BaseModel):
#     name: str = Field(min_length=2, max_length=120)
#     price: int = Field(gt=0)
#     in_stock: bool = Field(default=True)


# product1 = Product(name="Mustansir", price=1250)
# product1 = Product(name="Mustansir", price=-50) //Input should be greater than 0 [type=greater_than, input_value=-50, input_type=int]
# product1 = Product(name="", price=520) // String should have at least 2 characters [type=string_too_short, input_value='', input_type=str]
# print(product1)

# from enum import StrEnum

# from pydantic import BaseModel, Field, ValidationError


# class OrderStatus(StrEnum):
#     PENDING = "pending"
#     DELIVERED = "delivered"


# class Order(BaseModel):
#     id: str
#     customer: str
#     total: int = Field(gt=0)
#     status: OrderStatus = OrderStatus.PENDING


# rows = [
#     {"id": "A101", "customer": "Noor Foods", "total": 4500},
#     {"id": "A102", "customer": "Bilal Traders", "total": -200},
#     {"id": "A103", "total": 2300},
#     {
#         "id": "A104",
#         "customer": "Karachi Crafts",
#         "total": "7600",
#         "status": "delivered",
#     },
#     {"id": "A105", "customer": "Zara Textiles", "total": 3900, "status": "lost"},
# ]
# RowCount = 0
# rightOrders = 0
# orders: list[dict] = []
# for row in rows:
#     RowCount+=1
#     try:
#         order = Order.model_validate(row)
#         orders.append(order)
#         rightOrders+=1
#     except ValidationError as error:
#         for problem in error.errors():
#             print(f"Row {RowCount} rejected: {problem["loc"][0]}")

# print(f"{rightOrders} of {len(rows)} orders are valid")

# from pydantic import BaseModel, Field, ValidationError

# class Line(BaseModel):
#     item: str = Field(min_length=2, max_length=10)
#     quantity: int = Field(ge=0)
#     unit_price: int = Field(gt=0)

# class Invoice(BaseModel):
#     customer: str = Field(min_length=2, max_length=10)
#     lines: list[Line]

#     def total(self):
#         total = 0
#         for line in self.lines:
#             total += (line.quantity * line.unit_price)
#         return total

# data = {
#     "customer": "Noor Foods",
#     "lines": [
#         {"item": "Rice", "quantity": 2, "unit_price": 1450},
#         {"item": "Oil", "quantity": 1, "unit_price": 2100},
#         {"item": "Sugar", "quantity": 3, "unit_price": 160},
#     ],
# }

# cust = Invoice.model_validate(data)
# print(f"{cust.customer}: Rs {cust.total():,}")