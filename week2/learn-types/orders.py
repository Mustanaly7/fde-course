from enum import StrEnum

from pydantic import BaseModel, Field, ValidationError

def apply_discount(total, rate):
    if rate < 0 or rate > 1:
        raise ValueError(f"Discount rate must be between 0 and 1, got {rate}")
    return total - total * rate


def is_large(total):
    """An order of Rs 10,000 or more is large."""
    return total >= 10000

# Practice: testing with pytest

# 1. Testing a function
def format_rupees(amount):
    return f"Rs {amount:,}"

# 2. Find the bug
def grade(marks):
    if marks >= 50:
        return "Pass"
    return "Fail"

# 3. Testing bad input
def clean_email(email):
    email = email.strip().lower()
    if not email:
        raise ValueError("Email cannot be blank")
    if "@" not in email:
        raise ValueError("Email must contain '@'")
    return email

# 4. Testing a model

class OrderStatus(StrEnum):
    PENDING = "pending"
    DELIVERED = "delivered"

class Order(BaseModel):
    id: str
    customer: str
    total: int = Field(gt=0)
    status: OrderStatus = OrderStatus.PENDING