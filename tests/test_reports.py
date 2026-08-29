from datetime import datetime

from models.account import Account
from models.transaction import Transaction

from services.reports import (
    get_financial_summary,
    filter_by_category,
    filter_by_date_range,
    get_monthly_report
)


def create_test_account() -> Account:
    account = Account("Test Account", 0, "USD")

    account.add_transaction(
        Transaction(
            1000,
            "Salary",
            datetime(2026, 8, 1, 9, 0),
            "Monthly salary",
            "income"
        )
    )

    account.add_transaction(
        Transaction(
            200,
            "Food",
            datetime(2026, 8, 5, 12, 0),
            "Lunch",
            "expense"
        )
    )

    account.add_transaction(
        Transaction(
            100,
            "Transport",
            datetime(2026, 8, 10, 8, 0),
            "Taxi",
            "expense"
        )
    )

    account.add_transaction(
        Transaction(
            500,
            "Salary",
            datetime(2026, 7, 1, 9, 0),
            "Previous salary",
            "income"
        )
    )

    return account

def test_get_financial_summary():
    account = create_test_account()

    income, expense, balance = get_financial_summary(account)

    assert income == 1500
    assert expense == 300
    assert balance == 1200

def test_filter_by_category():
    account = create_test_account()

    results = filter_by_category(account, "Food")

    assert len(results) == 1
    assert results[0].category == "Food"
    assert results[0].amount == 200

def test_filter_by_category_is_case_insensitive():
    account = create_test_account()

    results = filter_by_category(account, "food")

    assert len(results) == 1
    assert results[0].category == "Food"

def test_filter_by_date_range():
    account = create_test_account()

    start_date = datetime(2026, 8, 1)
    end_date = datetime(2026, 8, 10, 23, 59, 59)

    results = filter_by_date_range(
        account,
        start_date,
        end_date
    )

    assert len(results) == 3

def test_filter_by_date_range_returns_empty_list():
    account = create_test_account()

    start_date = datetime(2025, 1, 1)
    end_date = datetime(2025, 1, 31)

    results = filter_by_date_range(
        account,
        start_date,
        end_date
    )

    assert results == []

def test_get_monthly_report():
    account = create_test_account()

    results = get_monthly_report(
        account,
        2026,
        8
    )

    assert len(results) == 3

def test_get_monthly_report_for_july():
    account = create_test_account()

    results = get_monthly_report(
        account,
        2026,
        7
    )

    assert len(results) == 1
    assert results[0].amount == 500

