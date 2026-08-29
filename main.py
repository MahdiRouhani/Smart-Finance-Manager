import sys
sys.stdout.reconfigure(encoding='utf-8')

from collections.abc import Callable

from models.account import Account
from services.storage import  load_account, save_account
from cli.menu import show_menu


from cli.handlers import (
    show_account,
    show_transactions,
    add_transaction,
    show_report,
    show_date_report,
    export_data
)


def main() -> None:
    """Run the main application loop."""

    account: Account = load_account()

    actions: dict[str, Callable[[Account], None]] = {
        "1": show_account,
        "2": show_transactions,
        "3": add_transaction,
        "4": show_report,
        "5": show_date_report,
        "6": export_data,
    }
    
    
    while True:
        show_menu()
        choice:str = input("Choose Option: ").strip()

        try:    

            if choice == "0":
                print("GoodBye 👋")
                break
            action = actions.get(choice)

            if action is None:
                print("❌Invalid Option")
                continue

            action(account)

        except (ValueError, OSError) as error :
            print(f"⚠️ Error: {error}")

if __name__ == "__main__":
    main()