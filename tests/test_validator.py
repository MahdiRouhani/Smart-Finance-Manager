import pytest
from datetime import datetime

from services.validator import (
    validate_amount,
    validate_transaction_type,
    validate_category,
    validate_description,
    validate_date
)

from config.constants import INCOME, EXPENSE

def test_validate_amount_accepts_positive_integer():
    validate_amount(100)


def test_validate_amount_accepts_positive_float():
    validate_amount(100.5)


def test_validate_amount_rejects_zero():
    with pytest.raises(ValueError):
        validate_amount(0)


def test_validate_amount_rejects_negative():
    with pytest.raises(ValueError):
        validate_amount(-100)


def test_validate_amount_rejects_invalid_type():
    with pytest.raises(ValueError):
        validate_amount("100")

def test_validate_transaction_type_accepts_income():
    validate_transaction_type(INCOME)


def test_validate_transaction_type_accepts_expense():
    validate_transaction_type(EXPENSE)


def test_validate_transaction_type_rejects_invalid_type():
    with pytest.raises(ValueError):
        validate_transaction_type("invalid")

def test_validate_category_accepts_valid_category():
    validate_category("Food")


def test_validate_category_rejects_empty_string():
    with pytest.raises(ValueError):
        validate_category("")


def test_validate_category_rejects_whitespace():
    with pytest.raises(ValueError):
        validate_category("   ")


def test_validate_category_rejects_non_string():
    with pytest.raises(ValueError):
        validate_category(123)

def test_validate_description_accepts_string():
    validate_description("Lunch")


def test_validate_description_accepts_empty_string():
    validate_description("")


def test_validate_description_rejects_non_string():
    with pytest.raises(ValueError):
        validate_description(123)

def test_validate_date_accepts_datetime():
    validate_date(datetime.now())


def test_validate_date_rejects_non_datetime():
    with pytest.raises(ValueError):
        validate_date("2026-08-17")

    