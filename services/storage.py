
import os
import json
from models.account import Account
from config.constants import (
    DATA_FILE,
    DEFAULT_ACCOUNT_NAME,
    DEFAULT_ACCOUNT_BALANCE,
    DEFAULT_CURRENCY
)

def save_account(
        account: Account, 
        filename: str= DATA_FILE) -> None:
    """Save the account data to a JSON file."""
    try:

        os.makedirs(os.path.dirname(filename), exist_ok=True)

        with open(filename, "w", encoding="utf-8")as file:
            json.dump(account.to_dict(), file, indent=4, ensure_ascii=False)

    except OSError as error:
        raise OSError(f"Failed to save account: {error}") from error

def load_account(filename: str= DATA_FILE) -> Account:
    """Load account data from a JSON file."""
    
    if not os.path.exists(filename):
        return Account(DEFAULT_ACCOUNT_NAME, 
                       DEFAULT_ACCOUNT_BALANCE, 
                       DEFAULT_CURRENCY)
    
    try:

        with open(filename, "r", encoding="utf-8") as file:
            data = json.load(file)
    except OSError as error:
        raise ValueError(
            f"Invalid account data: {error}"
        ) from error
    
    except OSError as error:
        raise OSError(
            f"Failed to read account file: {error}"
        ) from error

    return Account.from_dict(data)


