from datetime import datetime
from config.constants import INCOME, EXPENSE

def validate_amount(amount: int | float) -> None:

    """Validate that the amount is a positive number."""
    if not isinstance(amount, (int, float)):
        raise ValueError ("Amount must be number")
    
    if amount <= 0 :
        raise ValueError("Amount must be greater than 0")
    
def validate_transaction_type(transaction_type: str) -> None:
    """Validate that the transaction type is income or expense."""

    if transaction_type not in [INCOME, EXPENSE]:
        raise ValueError("Transaction type must be 'income' or 'expense'")
    
def validate_category(category: str) -> None:
    """Validate that the category is a non-empty string."""

    if not isinstance(category, str) or not category.strip():
        raise ValueError("Category must be a non-empty string")


def validate_description(description: str) -> None:
    """Validate that the description is a string."""

    if not isinstance(description, str):
        raise ValueError("Description must be a string")


def validate_date(date: datetime) -> None:
    """Validate that the date is a datetime object."""
    
    if not isinstance(date, datetime):
        raise ValueError("Date must be a datetime object")
    