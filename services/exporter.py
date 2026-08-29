import csv
import os
from models.account import Account
from services.reports import get_financial_summary

from config.constants import (CSV_EXPORT_FILE, TXT_EXPORT_FILE)

def export_to_csv(
        account: Account, 
        filename: str= CSV_EXPORT_FILE) -> None:
    """Export account transactions to a CSV file."""

    try:

        os.makedirs(os.path.dirname(filename), exist_ok=True)

        with open(filename, "w", newline="", encoding="utf-8")as file:
            writer = csv.writer(file)


            writer.writerow(["Amount", "Category", "Date", "Description", "Type"])


            for transaction in account.transactions:
                writer.writerow([
                    transaction.amount,
                    transaction.category,
                    transaction.date.strftime("%Y-%m-%d %H:%M"),
                    transaction.description,
                    transaction.type
                ])
    except OSError as error:
        raise OSError(
            f"Failed to export CSV file: {error}"
        ) from error
    
    print("📁 CSV exported successfully")


def export_to_txt(
          account: Account, 
          filename: str= TXT_EXPORT_FILE) -> None:
    """Export account transactions and summary to a TXT file."""

    try:

        os.makedirs(os.path.dirname(filename), exist_ok=True)

        with open(filename, "w", encoding="utf-8")as file :
            file.write("Smart Finance Report\n")
            file.write("=" *40 + "\n")

            for transaction in account.transactions:
                file.write(str(transaction) + "\n")

            file.write("=" * 40 + "\n")

            income, expense, balance = get_financial_summary(account)

            file.write(f"Total Income: {income}\n")
            file.write(f"Total Expense: {expense}\n")
            file.write(f"Net: {balance}\n")
    except OSError as error:
        raise OSError(
            f"Failed to export TXT file: {error}"
        ) from error
    
    print("📄 TXT report exported successfully")