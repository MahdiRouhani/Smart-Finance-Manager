from datetime import datetime

from models.account import Account
from models.transaction import Transaction


def test_account_creation():
    account = Account(
        "Test Account",
        1000,
        "USD"
    )

    assert account.name == "Test Account"
    assert account.balance == 1000
    assert account.currency == "USD"
    assert account.transactions == []


def test_account_add_income():
    account = Account("Test Account", 1000, "USD")

    transaction = Transaction(
        500,
        "Salary",
        datetime.now(),
        "Monthly salary",
        "income"
    )

    account.add_transaction(transaction)

    assert account.balance == 1500
    assert len(account.transactions) == 1
    assert account.transactions[0] == transaction


def test_account_add_expense():
    account = Account("Test Account", 1000, "USD")

    transaction = Transaction(
        200,
        "Food",
        datetime.now(),
        "Lunch",
        "expense"
    )

    account.add_transaction(transaction)

    assert account.balance == 800
    assert len(account.transactions) == 1
    assert account.transactions[0] == transaction


def test_account_multiple_transactions():
    account = Account("Test Account", 1000, "USD")

    income = Transaction(
        500,
        "Salary",
        datetime.now(),
        "Salary",
        "income"
    )

    expense = Transaction(
        200,
        "Food",
        datetime.now(),
        "Lunch",
        "expense"
    )

    account.add_transaction(income)
    account.add_transaction(expense)

    assert account.balance == 1300
    assert len(account.transactions) == 2

def test_account_to_dict():
    account = Account(
        "Test Account",
        1000,
        "USD"
    )

    transaction = Transaction(
        200,
        "Food",
        datetime(2026, 8, 17, 12, 30),
        "Lunch",
        "expense"
    )

    account.add_transaction(transaction)

    data = account.to_dict()

    assert data["name"] == "Test Account"
    assert data["balance"] == 800
    assert data["currency"] == "USD"

    assert len(data["transactions"]) == 1
    assert data["transactions"][0]["amount"] == 200

def test_account_from_dict():
    data = {
        "name": "Test Account",
        "balance": 800,
        "currency": "USD",
        "transactions": [
            {
                "amount": 200,
                "category": "Food",
                "date": "2026-08-17 12:30:00",
                "description": "Lunch",
                "type": "expense"
            }
        ]
    }

    account = Account.from_dict(data)

    assert account.name == "Test Account"
    assert account.balance == 800
    assert account.currency == "USD"

    assert len(account.transactions) == 1

    transaction = account.transactions[0]

    assert transaction.amount == 200
    assert transaction.category == "Food"
    assert transaction.description == "Lunch"
    assert transaction.type == "expense"

def test_account_serialization_round_trip():
    account = Account(
        "Test Account",
        1000,
        "USD"
    )

    income = Transaction(
        500,
        "Salary",
        datetime(2026, 8, 17, 9, 0),
        "Salary",
        "income"
    )

    expense = Transaction(
        200,
        "Food",
        datetime(2026, 8, 17, 12, 30),
        "Lunch",
        "expense"
    )

    account.add_transaction(income)
    account.add_transaction(expense)

    data = account.to_dict()
    restored = Account.from_dict(data)

    assert restored.name == account.name
    assert restored.balance == account.balance
    assert restored.currency == account.currency
    assert len(restored.transactions) == len(account.transactions)

    for original, restored_transaction in zip(
        account.transactions,
        restored.transactions
    ):
        assert restored_transaction.amount == original.amount
        assert restored_transaction.category == original.category
        assert restored_transaction.date == original.date
        assert restored_transaction.description == original.description
        assert restored_transaction.type == original.type