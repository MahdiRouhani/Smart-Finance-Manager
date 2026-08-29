from datetime import datetime

from models.account import Account
from models.transaction import Transaction

from services.storage import save_account
from services.exporter import export_to_csv, export_to_txt

from services.reports import (
    get_financial_summary,
    filter_by_category,
    get_monthly_report,
    filter_by_date_range
)

from config.constants import INCOME, EXPENSE

from cli.inputs import (
    get_float_input,
    get_int_input,
    get_choice_input,
    get_date_input,
    get_string_input
)

def add_transaction(account: Account) -> None:
    """Create and save a new transaction for the account."""

    amount: float = get_float_input("Amount: ")

    category: str = get_string_input("Category: ").strip()

    description: str = get_string_input("Description: ").strip()

    transaction_type: str = get_choice_input(f"Type ({INCOME}/{EXPENSE}): ", [INCOME, EXPENSE])

    transaction: Transaction = Transaction(
        amount,
        category,
        datetime.now(),
        description,
        transaction_type
    )

    account.add_transaction(transaction)
    save_account(account)
    print("✅ Transaction added successfully")


def show_transactions(account: Account) -> None:

    """Display all transactions of the account."""

    if not account.transactions:
        print("📭 No transactions found.")
        return

    for transaction in account.transactions:
        print(transaction)   

def show_report(account: Account) -> None:

    """Display the financial summary of the account."""
    print("\n Financial Report")
    print("=" * 40)

    income, expense, balance = get_financial_summary(account)

    print(f"💰 Total Income  : {income}")
    print(f"💰 Total Expense : {expense}")
    print(f"💰 Total Balance : {balance}")

    print("=" * 40)


def show_by_category(account: Account) -> None:
    """Display transactions filtered by category."""

    category: str = get_string_input("Enter category: ")
    results = filter_by_category(account, category)

    print(f"\n Transactions in  '{category}': ")
    print("-" *40)

    if not results:
        print(f"📭 No transactions found for category '{category}'.")
        return
    for transaction in results:
        print(transaction)

def show_date_report(account: Account) -> None:
    """Display transactions filtered by month or date range."""

    print("\n Date Report")
    print("=" *40)

    print("1. Monthly Report")
    print("2. Custom Range")

    choice: str = get_choice_input("Choose Option: ", ["1", "2"])

    if choice == "1":
        year: int = get_int_input("Year (e.g. 2025): ")
        month: int = get_int_input("Month (1-12): ")

        results: list[Transaction] = get_monthly_report(account, year, month)

    elif choice == "2":

        start_date: datetime = get_date_input(
            "Start date (YYYY-MM-DD): "
        )

        end_date: datetime = get_date_input(
            "End date (YYYY-MM-DD): "
        )

        results: list[Transaction] = filter_by_date_range(account, start_date, end_date)
    
    else:
        return
    if not results:
        print("📭 No transactions found for this period.")
        return
    
    print("\n Results:")
    print("-" * 40)

    for transaction in results:
        print(transaction)


def export_data(account: Account) -> None:
    """Display the export menu and export account data."""

    print("\n📁 EXPORT MENU")
    print("1. Export CSV")
    print("2. Export TXT")

    choice: str = get_choice_input("Choose Option: ", ["1", "2"])
    
    if choice == "1":
        export_to_csv(account)

    elif choice == "2":
        export_to_txt(account)


def show_account(account: Account) -> None:
    """Display account information"""

    print(f"Name: {account.name}")
    print(f"Balance: {account.balance}")
    print(f"Currency: {account.currency}")
    
