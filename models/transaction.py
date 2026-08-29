from datetime import datetime
from services.validator import (
    validate_amount,
    validate_transaction_type,
    validate_category,
    validate_description,
    validate_date
)



class Transaction:
    """Represent a financial transaction."""
    def __init__(
            self, 
            amount: float, 
            category: str, 
            date: datetime, 
            description: str, 
            transaction_type: str) -> None:
        """Initialize a transaction with validated data."""

        validate_amount(amount)
        validate_category(category)
        validate_date(date)
        validate_description(description)
        validate_transaction_type(transaction_type)

        self.amount: float = amount
        self.category: str = category
        self.date: datetime = date
        self.description: str = description
        self.type: str = transaction_type

    def __str__(self) -> str:
        """Return a readable string representation of the transaction."""
        return(
        f"📅 Date: {self.date.strftime('%Y-%m-%d')}\n"
        f"📂 Category: {self.category}\n"
        f"💰 Amount: {self.amount}\n"
        f"📝 Description: {self.description}\n"
        )


    def to_dict(self) -> dict:
        """Convert the transaction object to a dictionary."""
        return {
            "amount": self.amount,
            "category": self.category,
            "date": self.date.strftime("%Y-%m-%d %H:%M:%S"),
            "description": self.description,
            "type": self.type

        }
    
    @classmethod
    def from_dict(cls, data: dict) -> "Transaction":
        """Create a Transaction object from a dictionary."""

        return cls(
            data["amount"],
            data["category"],
            datetime.strptime(data["date"], "%Y-%m-%d %H:%M:%S"),
            data["description"],
            data["type"],

        )
