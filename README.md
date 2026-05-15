# Bank Management System

## Project Structure
```
bank_management_system/
│
├── main.py                          ← entry point
│
├── schema.sql                       ← run this first in MySQL
│
├── database/
│   ├── __init__.py
│   ├── db_connection.py             ← MySQL connection
│   └── database_handler.py         ← all DB operations
│
├── models/
│   ├── __init__.py
│   ├── person.py
│   ├── customer.py
│   ├── employee.py                  ← NEW (was missing → ImportError)
│   ├── receptionist.py
│   └── bank_account.py
│
├── services/
│   ├── __init__.py
│   ├── customer_service.py
│   └── account_service.py
│
├── gui/
│   ├── __init__.py
│   ├── dashboard.py
│   ├── customer_window.py
│   └── account_window.py
│
└── data_structures/
    ├── __init__.py
    └── data_structures.py
```

## Setup

### 1. Create the database
```bash
mysql -u root -p < schema.sql
```

### 2. Install dependencies
```bash
pip install mysql-connector-python
```

### 3. Configure DB password
Edit `database/db_connection.py` and set your MySQL password.

### 4. Run
```bash
python main.py
```

---

## Bugs Fixed

| # | File | Bug | Fix |
|---|------|-----|-----|
| 1 | `database_handler.py` | `create_account` defined twice — Python kept only the broken 2nd version that wrote `customer_id` into `account_number` column | Removed duplicate; one correct method: `INSERT INTO accounts (customer_id, balance)` |
| 2 | `database_handler.py` | `add_customer()` returned `None` → caller had no way to get the new `customer_id` | Now returns `cursor.lastrowid` |
| 3 | `customer_service.py` | Discarded `add_customer()` return value → `customer_id` was lost | Now returns `(message, customer_id)` tuple |
| 4 | `customer_window.py` | Ignored service return value → could never show or use new `customer_id` | Unpacks `(message, customer_id)` and shows ID in success dialog |
| 5 | `account_service.py` | `amount` arrived as string from GUI; `if amount <= 0` raised `TypeError` crash | `float(amount)` cast at service boundary with try/except |
| 6 | `account_service.py` | MySQL `DECIMAL` balance not cast → type-mixing `TypeError` in `BankAccount` | `float(account_data[2])` before passing to `BankAccount` |
| 7 | `account_window.py` | Same string-amount bug at GUI layer | `float(amount)` with user-friendly error message |
| 8 | `models/employee.py` | File did not exist → `ImportError` crashed models package on startup | Created `employee.py` with `Employee(Person)` class |
| 9 | `dashboard.py` | `open_dashboard()` called at module level → GUI launched on import | Removed bare call; `main.py` calls it properly |
| 10 | `bank_account.py` | `balance` not cast to `float` → arithmetic errors with `Decimal` input | `self.__balance = float(balance)` |
