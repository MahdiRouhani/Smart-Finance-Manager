from datetime import datetime
from models.account import Account
from models.transaction import Transaction
from config.constants import INCOME, EXPENSE

def get_financial_summary(account: Account) -> tuple[float, float, float]:
    income = get_total_income(account)
    expense = get_total_expense(account)
    balance = get_balance_summary(account)

    return income, expense, balance


def get_total_income(account: Account) -> float:
    """Calculate the total income of the account."""
    return sum(transaction.amount for transaction in account.transactions if transaction.type == INCOME)

def get_total_expense(account: Account) -> float:
    """Calculate the total expense of the account."""
    return sum(transaction.amount for transaction in account.transactions if transaction.type == EXPENSE)

def get_balance_summary(account:Account ) -> float:
    """Calculate the account balance from income and expenses."""
    income = get_total_income(account)
    expense = get_total_expense(account)

    return income - expense


def filter_by_category(
        account: Account, 
        category: str) -> list[Transaction]:
    """Return transactions that match the given category."""
    return [transaction for transaction in account.transactions if transaction.category.lower() == category.lower()]



def filter_by_date_range(
        account: Account, 
        start_date: datetime, 
        end_date: datetime) -> list[Transaction]:
    """Return transactions within the specified date range."""
    return[
        transaction for transaction in account.transactions
        if start_date <= transaction.date <= end_date
    ]

def get_monthly_report(
        account: Account, 
        year: int, 
        month: int) -> list[Transaction]:
    """Return transactions for the specified year and month."""
    return[
        transaction
        for transaction in account.transactions
        if transaction.date.year == year and transaction.date.month == month
    ]

