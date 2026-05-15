from database.database_handler import DatabaseHandler
from models.bank_account import BankAccount


class AccountService:

    def __init__(self):
        self.db = DatabaseHandler()

    # =====================
    # CREATE ACCOUNT
    # =====================
    def create_account(self, customer_id, balance=0.0):
        """
        FIX: Now captures and returns the new account_number so the GUI
             can display it immediately after creation.

        Returns
        -------
        str  — user-facing result message that includes the account number
        """
        if customer_id <= 0:
            return "Invalid Customer ID"

        account_number = self.db.create_account(customer_id, float(balance))
        return f"Account Created Successfully. Account Number: {account_number}"

    # =====================
    # DEPOSIT
    # =====================
    def deposit(self, account_number, amount):
        """
        FIX: amount arrives from Entry.get() as a raw string.
             Original code did  `if amount <= 0`  on a string →
             TypeError: '<=' not supported between str and int.
             We now cast to float at the service boundary.
        """
        # --- type coercion at service boundary ---
        try:
            amount = float(amount)
        except (ValueError, TypeError):
            return "Invalid amount. Please enter a numeric value."

        if amount <= 0:
            return "Amount must be greater than 0"

        account_data = self.db.get_account(account_number)
        if not account_data:
            return "Account Not Found"

        # Column order: [0]=account_number [1]=customer_id [2]=balance [3]=created_at
        # FIX: cast balance to float — MySQL DECIMAL comes back as Python Decimal,
        #      mixing Decimal + float in BankAccount arithmetic raises TypeError.
        account = BankAccount(
            account_data[0],
            account_data[1],
            float(account_data[2])
        )

        new_balance = account.deposit(amount)
        self.db.update_balance(account_number, new_balance)
        return f"Deposit Successful. New Balance: {new_balance:.2f}"

    # =====================
    # WITHDRAW
    # =====================
    def withdraw(self, account_number, amount):
        """
        FIX: same string-amount TypeError as deposit — cast at boundary.
        """
        try:
            amount = float(amount)
        except (ValueError, TypeError):
            return "Invalid amount. Please enter a numeric value."

        if amount <= 0:
            return "Amount must be greater than 0"

        account_data = self.db.get_account(account_number)
        if not account_data:
            return "Account Not Found"

        account = BankAccount(
            account_data[0],
            account_data[1],
            float(account_data[2])
        )

        result = account.withdraw(amount)

        # BankAccount.withdraw() returns the string "Insufficient Balance"
        # when funds are too low — propagate as-is.
        if isinstance(result, str):
            return result

        self.db.update_balance(account_number, result)
        return f"Withdraw Successful. New Balance: {result:.2f}"

    # =====================
    # GET ACCOUNT INFO
    # =====================
    def get_account(self, account_number):
        account_data = self.db.get_account(account_number)
        if not account_data:
            return "Account Not Found"
        return {
            "account_number": account_data[0],
            "customer_id":    account_data[1],
            "balance":        float(account_data[2]),
        }
