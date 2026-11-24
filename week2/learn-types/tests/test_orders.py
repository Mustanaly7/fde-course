import pytest
from pydantic import ValidationError
from orders import apply_discount, format_rupees, is_large, grade, clean_email, Order


# Discount
def test_half_price():
    assert apply_discount(1000, 0.5) == 500

def test_rate_above_one_is_rejected():
    with pytest.raises(ValueError):
        apply_discount(12800, 10)

# is_large
def test_small_order_is_not_large():
    assert not is_large(4500)


def test_exactly_ten_thousand_is_large():
    assert is_large(10000)

# Format Rupees 
def test_format_rupees_12800():
    assert format_rupees(12800) == "Rs 12,800"


def test_format_rupees_999():
    assert format_rupees(999) == "Rs 999"


def test_format_rupees_1250000():
    assert format_rupees(1250000) == "Rs 1,250,000"


def test_format_rupees_zero():
    assert format_rupees(0) == "Rs 0"

# Grade Tests

def test_grade_49():
    assert grade(49) == "Fail"

def test_grade_50():
    assert grade(50) == "Pass"

def test_grade_51():
    assert grade(51) == "Pass"

# Email Tests

def test_clean_email_strips_and_lowercases():
    assert clean_email("  Noor@Example.com ") == "noor@example.com"


def test_clean_email_blank_raises():
    with pytest.raises(ValueError):
        clean_email("")


def test_clean_email_missing_at_raises():
    with pytest.raises(ValueError):
        clean_email("noorexample.com")

# Order Tests
def test_order_total_string_coerced_to_int():
    order = Order.model_validate(
        {"id": "A101", "customer": "Noor Foods", "total": "4500"}
    )
    assert order.total == 4500
    assert isinstance(order.total, int)


def test_order_negative_total_raises():
    with pytest.raises(ValidationError):
        Order.model_validate({"id": "A102", "customer": "Bilal Traders", "total": -200})