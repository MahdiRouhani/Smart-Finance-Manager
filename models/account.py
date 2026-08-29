from models.transaction import Transaction
from config.constants import INCOME, EXPENSE

class Account:
    """Represent a financial account and its transactions."""

    def __init__(
            self, 
            name: str, 
            balance: float =0.0, 
            currency: str ="USD") -> None:
        """Initialize an account with its basic information."""

        self.name: str = name
        self.balance: float = balance
        self.currency: str = currency
        self.transactions: list[Transaction] = []

    def add_transaction(self, transaction: Transaction) -> None:
        """Add a transaction and update the account balance."""
        
        self.transactions.append(transaction)
      
        if transaction.type == INCOME:
            self.balance += transaction.amount

        elif transaction.type == EXPENSE:
            self.balance -= transaction.amount


    def to_dict(self) -> dict:
        """Convert the account object to a dictionary."""
        return {
            "name": self.name,
            "balance": self.balance,
            "currency": self.currency,
            "transactions": [transaction.to_dict() for transaction in self.transactions]
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> "Account":
        """Create an Account object from a dictionary."""
        
        account = cls(
            data["name"],
            data["balance"],
            data.get("currency", "USD")
        )

        account.transactions = [
            Transaction.from_dict(transaction_data)
            for transaction_data in data.get("transactions", [])
        ]

        return account
