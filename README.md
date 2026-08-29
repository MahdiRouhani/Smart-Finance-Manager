# 💰 Smart Finance Manager

A command-line personal finance manager built primarily with Python's standard library.

This project was built to practice Python fundamentals, Object-Oriented Programming,
file handling, data persistence, validation, reporting, testing, and clean code structure.

---

## 🚀 Features

- Add income and expense transactions
- Track account balance
- View transaction history
- Generate financial reports
- Filter transactions by category
- Generate monthly reports
- Filter transactions by date range
- Save and load data using JSON
- Export transactions to CSV
- Export financial reports to TXT
- Input validation
- Error handling
- Automated tests with pytest

---

## 🛠 Technologies & Concepts

- Python 3
- Object-Oriented Programming (OOP)
- Composition
- Class Methods
- Type Hinting
- JSON
- CSV
- datetime
- Exception Handling
- pytest

---

## 📁 Project Structure

```text
Smart-Finance-Manager/
│
├── models/
│   ├── account.py
│   └── transaction.py
│
├── services/
│   ├── storage.py
│   ├── exporter.py
│   ├── reports.py
│   └── validator.py
│
├── tests/
│
├── data/
│
├── exports/
│
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

### `models`

Contains the core data models of the application.

- `account.py` — Account management and transaction handling
- `transaction.py` — Transaction data and serialization

### `services`

Contains the application's business logic.

- `storage.py` — Saving and loading account data
- `exporter.py` — Exporting data to CSV and TXT
- `reports.py` — Financial reports and transaction filtering
- `validator.py` — Input validation

### `tests`

Contains automated tests for the application.

### `data`

Stores persistent account data in JSON format.

### `exports`

Contains generated CSV and TXT reports.

---

## 🎯 Project Goals

The main goal of this project was to strengthen Python fundamentals
by building a complete CLI application from scratch.

The project focuses on writing clean, modular, maintainable,
and testable Python code.

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone <your-repository-url>
```

### 2. Navigate to the project directory

```bash
cd Smart-Finance-Manager
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows:**

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run

Start the application with:

```bash
python main.py
```

The application provides a CLI menu for managing accounts,
transactions, reports, and exports.

---

## 🧪 Testing

Run the test suite with:

```bash
pytest
```

The project uses `pytest` for automated testing.

### Test Results

```text
61 tests passed
```

---

## 📚 What I Learned

Through this project, I practiced:

- Python classes and objects
- Object-Oriented Programming
- Encapsulation and composition
- Class methods
- Type hinting
- Exception handling
- JSON serialization and deserialization
- File handling
- CSV and TXT exporting
- Datetime handling
- CLI application design
- Input validation
- Modular project structure
- Unit testing with pytest
- Refactoring and clean code

---

## 🔮 Future Improvements

Possible future improvements:

- SQLite database
- GUI interface
- Authentication
- Advanced financial analytics
- Data visualization
- REST API
- Web version

---

## 📄 License

This project is created for educational purposes.