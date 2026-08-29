import pytest
from datetime import datetime

from models.transaction import Transaction

def test_transaction_creation():
    transaction = Transaction(
        100.0,
        "Food",
        datetime.now(),
        "Lunch",
        "expense"
    )

    assert transaction.amount == 100.0
    assert transaction.category == "Food"
    assert transaction.description == "Lunch"
    assert transaction.type == "expense"

def test_transaction_amount_must_be_positive():
    with pytest.raises(ValueError):
        Transaction(
            0,
            "Food",
            datetime.now(),
            "Lunch",
            "expense"
        )


def test_transaction_negative_amount():
    with pytest.raises(ValueError):
        Transaction(
            -100,
            "Food",
            datetime.now(),
            "Lunch",
            "expense"
        )

def test_transaction_type_must_be_valid():
    with pytest.raises(ValueError):
        Transaction(
            100,
            "Food",
            datetime.now(),
            "Lunch",
            "invalid"
        )

def test_transaction_category_cannot_be_empty():
    with pytest.raises(ValueError):
        Transaction(
            100,
            "",
            datetime.now(),
            "Lunch",
            "expense"
        )

def test_transaction_category_must_be_string():
    with pytest.raises(ValueError):
        Transaction(
            100,
            123,
            datetime.now(),
            "Lunch",
            "expense"
        )

def test_transaction_description_must_be_string():
    with pytest.raises(ValueError):
        Transaction(
            100,
            "Food",
            datetime.now(),
            123,
            "expense"
        )

def test_transaction_date_must_be_datetime():
    with pytest.raises(ValueError):
        Transaction(
            100,
            "Food",
            "2026-08-17",
            "Lunch",
            "expense"
        )

def test_transaction_to_dict():
    date = datetime(2026, 8, 17, 12, 30, 0)

    transaction = Transaction(
        100,
        "Food",
        date,
        "Lunch",
        "expense"
    )

    data = transaction.to_dict()

    assert data["amount"] == 100
    assert data["category"] == "Food"
    assert data["date"] == "2026-08-17 12:30:00"
    assert data["description"] == "Lunch"
    assert data["type"] == "expense"

def test_transaction_from_dict():
    data = {
        "amount": 100,
        "category": "Food",
        "date": "2026-08-17 12:30:00",
        "description": "Lunch",
        "type": "expense"
    }

    transaction = Transaction.from_dict(data)

    assert transaction.amount == 100
    assert transaction.category == "Food"
    assert transaction.date == datetime(2026, 8, 17, 12, 30, 0)
    assert transaction.description == "Lunch"
    assert transaction.type == "expense"

def test_transaction_serialization_round_trip():
    original = Transaction(
        250,
        "Shopping",
        datetime(2026, 8, 17, 15, 45, 0),
        "New shoes",
        "expense"
    )

    data = original.to_dict()
    restored = Transaction.from_dict(data)

    assert restored.amount == original.amount
    assert restored.category == original.category
    assert restored.date == original.date
    assert restored.description == original.description
    assert restored.type == original.type