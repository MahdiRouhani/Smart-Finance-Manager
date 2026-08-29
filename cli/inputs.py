from datetime import datetime


def get_float_input(prompt: str) -> float:
    """Get a valid number from the user."""

    while True:
        user_input: str = input(prompt).strip()
        try:
            return float(user_input)
        except ValueError:
            print("❌ Please enter a valid number.")

def get_int_input(prompt: str) -> int:
    """Get a valid integer from the user."""

    while True:
        user_input: str = input(prompt).strip()

        try:
            return int(user_input)

        except ValueError:
            print("❌ Please enter a valid integer.")

def get_choice_input(prompt: str, valid_choices: list[str]) -> str:
    """Get a valid choice from the user."""

    while True:
        choice: str = input(prompt).strip()
        if choice in valid_choices:
            return choice
        print("❌ Invalid option. Please try again.")

def get_date_input(prompt: str) -> datetime:
    """Get a valid date from the user."""

    while True:
        date_string: str = input(prompt).strip()
        try:
            return datetime.strptime(date_string,"%Y-%m-%d")
        except ValueError:
            print(" ❌ Invalid date. Use YYYY-MM-DD")

def get_string_input(prompt: str) -> str:
    """Get a non-empty string from the user."""

    while True:
        value: str = input(prompt).strip()

        if value:
            return value

        print("❌ Input cannot be empty.")