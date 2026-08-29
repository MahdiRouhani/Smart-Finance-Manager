from datetime import datetime

from models.account import Account
from models.transaction import Transaction
from services.storage import save_account, load_account

from config.constants import (
    DEFAULT_ACCOUNT_NAME,
    DEFAULT_ACCOUNT_BALANCE,
    DEFAULT_CURRENCY
)
def create_test_account() -> Account:
    account = Account("Test Account", 1000, "USD")

    account.add_transaction(
        Transaction(
            500,
            "Salary",
            datetime(2026, 8, 17, 9, 0),
            "Monthly salary",
            "income"
        )
    )

    account.add_transaction(
        Transaction(
            200,
            "Food",
            datetime(2026, 8, 17, 12, 0),
            "Lunch",
            "expense"
        )
    )

    return account

def test_save_account(tmp_path):
    account = create_test_account()

    file_path = tmp_path / "account.json"

    save_account(account, str(file_path))

    assert file_path.exists()

def test_load_account(tmp_path):
    account = create_test_account()

    file_path = tmp_path / "account.json"

    save_account(account, str(file_path))

    loaded_account = load_account(str(file_path))

    assert loaded_account.name == account.name
    assert loaded_account.balance == account.balance
    assert loaded_account.currency == account.currency

    assert len(loaded_account.transactions) == 2

def test_loaded_transactions_are_correct(tmp_path):
    account = create_test_account()

    file_path = tmp_path / "account.json"

    save_account(account, str(file_path))

    loaded_account = load_account(str(file_path))

    first_transaction = loaded_account.transactions[0]

    assert first_transaction.amount == 500
    assert first_transaction.category == "Salary"
    assert first_transaction.description == "Monthly salary"
    assert first_transaction.type == "income"

    second_transaction = loaded_account.transactions[1]

    assert second_transaction.amount == 200
    assert second_transaction.category == "Food"
    assert second_transaction.description == "Lunch"
    assert second_transaction.type == "expense"

def test_save_and_load_round_trip(tmp_path):
    account = create_test_account()

    file_path = tmp_path / "account.json"

    save_account(account, str(file_path))

    loaded_account = load_account(str(file_path))

    assert loaded_account.to_dict() == account.to_dict() 

def test_load_account_when_file_does_not_exist(tmp_path):
    file_path = tmp_path / "does_not_exist.json"

    account = load_account(str(file_path))

    assert account.name == DEFAULT_ACCOUNT_NAME
    assert account.balance == DEFAULT_ACCOUNT_BALANCE
    assert account.currency == DEFAULT_CURRENCY
    assert account.transactions == [] 