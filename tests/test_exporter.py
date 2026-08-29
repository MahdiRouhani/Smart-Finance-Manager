from datetime import datetime

from models.account import Account
from models.transaction import Transaction

from services.exporter import (
    export_to_csv,
    export_to_txt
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

def test_export_to_csv(tmp_path):
    account = create_test_account()

    file_path = tmp_path / "transactions.csv"

    export_to_csv(account, str(file_path))

    assert file_path.exists()

def test_export_to_csv_content(tmp_path):
    account = create_test_account()

    file_path = tmp_path / "transactions.csv"

    export_to_csv(account, str(file_path))

    content = file_path.read_text(encoding="utf-8")

    assert "Amount,Category,Date,Description,Type" in content

    assert "500" in content
    assert "Salary" in content
    assert "Monthly salary" in content
    assert "income" in content

    assert "200" in content
    assert "Food" in content
    assert "Lunch" in content
    assert "expense" in content

def test_export_to_csv_transaction_count(tmp_path):
    account = create_test_account()

    file_path = tmp_path / "transactions.csv"

    export_to_csv(account, str(file_path))

    lines = file_path.read_text(
        encoding="utf-8"
    ).splitlines()

    assert len(lines) == 3

def test_export_to_txt(tmp_path):
    account = create_test_account()

    file_path = tmp_path / "report.txt"

    export_to_txt(account, str(file_path))

    assert file_path.exists()

def test_export_to_txt_content(tmp_path):
    account = create_test_account()

    file_path = tmp_path / "report.txt"

    export_to_txt(account, str(file_path))

    content = file_path.read_text(
        encoding="utf-8"
    )

    assert "Smart Finance Report" in content

    assert "Total Income: 500" in content
    assert "Total Expense: 200" in content
    assert "Net: 300" in content

    assert "Salary" in content
    assert "Monthly salary" in content

    assert "Food" in content
    assert "Lunch" in content

