from models.account import Account
from main import main
from cli.handlers import show_transactions ,show_by_category, show_date_report

def test_main_exit(monkeypatch, capsys):
    inputs = iter([
        "0"
    ])

    monkeypatch.setattr(
        "builtins.input",
        lambda _: next(inputs)
    )

    main()

    captured = capsys.readouterr()

    assert "GoodBye" in captured.out

def test_main_invalid_option(monkeypatch, capsys):
    inputs = iter([
        "99",
        "0"
    ])

    monkeypatch.setattr(
        "builtins.input",
        lambda _: next(inputs)
    )

    main()

    captured = capsys.readouterr()

    assert "Invalid Option" in captured.out
    assert "GoodBye" in captured.out

def test_main_show_account(monkeypatch, capsys):
    account = Account(
        "Test Account",
        1500,
        "USD"
    )

    inputs = iter([
        "1",
        "0"
    ])

    monkeypatch.setattr(
        "main.load_account",
        lambda: account
    )

    monkeypatch.setattr(
        "builtins.input",
        lambda _: next(inputs)
    )

    main()

    captured = capsys.readouterr()

    assert "Test Account" in captured.out
    assert "1500" in captured.out
    assert "USD" in captured.out

from datetime import datetime

from models.transaction import Transaction

def test_main_show_transactions(monkeypatch, capsys):
    account = Account(
        "Test Account",
        1000,
        "USD"
    )

    transaction = Transaction(
        200,
        "Food",
        datetime(2026, 8, 17, 12, 0),
        "Lunch",
        "expense"
    )

    account.add_transaction(transaction)

    inputs = iter([
        "2",
        "0"
    ])

    monkeypatch.setattr(
        "main.load_account",
        lambda: account
    )

    monkeypatch.setattr(
        "builtins.input",
        lambda _: next(inputs)
    )

    main()

    captured = capsys.readouterr()

    assert "Food" in captured.out
    assert "Lunch" in captured.out
    assert "200" in captured.out

def test_main_show_report(monkeypatch, capsys):
    account = Account(
        "Test Account",
        1000,
        "USD"
    )

    account.add_transaction(
        Transaction(
            500,
            "Salary",
            datetime(2026, 8, 17, 9, 0),
            "Salary",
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

    inputs = iter([
        "4",
        "0"
    ])

    monkeypatch.setattr(
        "main.load_account",
        lambda: account
    )

    monkeypatch.setattr(
        "builtins.input",
        lambda _: next(inputs)
    )

    main()

    captured = capsys.readouterr()

    assert "Total Income" in captured.out
    assert "500" in captured.out

    assert "Total Expense" in captured.out
    assert "200" in captured.out

    assert "Total Balance" in captured.out
    assert "300" in captured.out

def test_main_add_transaction(monkeypatch):
    account = Account(
        "Test Account",
        1000,
        "USD"
    )

    inputs = iter([
        "3",
        "500",
        "Salary",
        "Monthly salary",
        "income",
        "0"
    ])

    monkeypatch.setattr(
        "main.load_account",
        lambda: account
    )

    monkeypatch.setattr(
        "main.save_account",
        lambda account: None
    )

    monkeypatch.setattr(
        "builtins.input",
        lambda _: next(inputs)
    )

    main()

    assert len(account.transactions) == 1

    transaction = account.transactions[0]

    assert transaction.amount == 500
    assert transaction.category == "Salary"
    assert transaction.description == "Monthly salary"
    assert transaction.type == "income"

    assert account.balance == 1500

def test_show_transactions_empty_account(capsys):
    account = Account("Test Account")

    show_transactions(account)

    captured = capsys.readouterr()

    assert "No transactions found" in captured.out

def test_show_by_category_no_results(capsys, monkeypatch):
    account = Account("Test Account")

    monkeypatch.setattr(
        "builtins.input",
        lambda _: "food"
    )

    show_by_category(account)

    captured = capsys.readouterr()

    assert "No transactions found for category" in captured.out

def test_show_date_report_no_results(monkeypatch, capsys):
    account = Account("Test Account")

    inputs = iter([
        "1",
        "2025",
        "1"
    ])

    monkeypatch.setattr(
        "builtins.input",
        lambda _: next(inputs)
    )

    show_date_report(account)

    captured = capsys.readouterr()

    assert "No transactions found for this period" in captured.out