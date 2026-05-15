from database.db_connection import connect_database


class DatabaseHandler:

    # =====================
    # ADD CUSTOMER
    # =====================
    def add_customer(self, full_name, phone, email, password):
        """
        Insert a new customer row.
        FIX: Now returns cursor.lastrowid so the caller always has
             the real auto-generated customer_id (was returning None before).
        """
        connection = connect_database()
        cursor = connection.cursor()
        try:
            query = """
            INSERT INTO customers (full_name, phone, email, password)
            VALUES (%s, %s, %s, %s)
            """
            cursor.execute(query, (full_name, phone, email, password))
            connection.commit()
            return cursor.lastrowid   # ← real customer_id
        except Exception as e:
            connection.rollback()
            raise e
        finally:
            cursor.close()
            connection.close()

    # =====================
    # GET CUSTOMERS
    # =====================
    def get_customers(self):
        connection = connect_database()
        cursor = connection.cursor()
        try:
            cursor.execute("SELECT * FROM customers")
            return cursor.fetchall()
        finally:
            cursor.close()
            connection.close()

    # =====================
    # GET LAST CUSTOMER ID
    # =====================
    def get_last_customer_id(self):
        """Fallback helper: returns the highest customer_id currently in the table."""
        connection = connect_database()
        cursor = connection.cursor()
        try:
            cursor.execute("SELECT MAX(customer_id) FROM customers")
            result = cursor.fetchone()
            return result[0] if result and result[0] is not None else None
        finally:
            cursor.close()
            connection.close()

    # =====================
    # GET CUSTOMER BY ID
    # =====================
    def get_customer_by_id(self, customer_id):
        connection = connect_database()
        cursor = connection.cursor()
        try:
            cursor.execute(
                "SELECT * FROM customers WHERE customer_id = %s",
                (customer_id,)
            )
            return cursor.fetchone()
        finally:
            cursor.close()
            connection.close()

    # =====================
    # UPDATE CUSTOMER
    # =====================
    def update_customer(self, customer_id, full_name, phone, email):
        connection = connect_database()
        cursor = connection.cursor()
        try:
            query = """
            UPDATE customers
            SET full_name = %s, phone = %s, email = %s
            WHERE customer_id = %s
            """
            cursor.execute(query, (full_name, phone, email, customer_id))
            connection.commit()
        except Exception as e:
            connection.rollback()
            raise e
        finally:
            cursor.close()
            connection.close()

    # =====================
    # DELETE CUSTOMER
    # =====================
    def delete_customer(self, customer_id):
        connection = connect_database()
        cursor = connection.cursor()
        try:
            cursor.execute(
                "DELETE FROM customers WHERE customer_id = %s",
                (customer_id,)
            )
            connection.commit()
        except Exception as e:
            connection.rollback()
            raise e
        finally:
            cursor.close()
            connection.close()

    # =====================
    # CREATE ACCOUNT
    # =====================
    # FIX: The original file defined this method TWICE.
    #   • 1st definition (line 82):  INSERT INTO accounts (customer_id, balance)  ← correct
    #   • 2nd definition (line 118): INSERT INTO accounts (account_number, balance)← wrong
    #   Python silently kept only the 2nd, so customer_id was never written → defaulted to 0,
    #   and whatever value was passed as customer_id landed in account_number instead.
    #   Solution: one method, correct columns. account_number is AUTO_INCREMENT in schema.
    def create_account(self, customer_id, balance=0.0):
        """
        Create a bank account for an existing customer.
        account_number is AUTO_INCREMENT — never pass it in from Python.
        Returns the new account_number.
        """
        if not customer_id:
            raise ValueError(
                "customer_id must be a valid non-zero integer."
            )
        connection = connect_database()
        cursor = connection.cursor()
        try:
            query = """
            INSERT INTO accounts (customer_id, balance)
            VALUES (%s, %s)
            """
            cursor.execute(query, (int(customer_id), float(balance)))
            connection.commit()
            return cursor.lastrowid   # new account_number
        except Exception as e:
            connection.rollback()
            raise e
        finally:
            cursor.close()
            connection.close()

    # =====================
    # GET ACCOUNT
    # =====================
    def get_account(self, account_number):
        connection = connect_database()
        cursor = connection.cursor()
        try:
            cursor.execute(
                "SELECT * FROM accounts WHERE account_number = %s",
                (account_number,)
            )
            return cursor.fetchone()
        finally:
            cursor.close()
            connection.close()

    # =====================
    # GET ACCOUNT BY CUSTOMER
    # =====================
    def get_account_by_customer(self, customer_id):
        connection = connect_database()
        cursor = connection.cursor()
        try:
            cursor.execute(
                "SELECT * FROM accounts WHERE customer_id = %s",
                (customer_id,)
            )
            return cursor.fetchone()
        finally:
            cursor.close()
            connection.close()

    # =====================
    # UPDATE BALANCE
    # =====================
    def update_balance(self, account_number, new_balance):
        connection = connect_database()
        cursor = connection.cursor()
        try:
            cursor.execute(
                "UPDATE accounts SET balance = %s WHERE account_number = %s",
                (float(new_balance), int(account_number))
            )
            connection.commit()
        except Exception as e:
            connection.rollback()
            raise e
        finally:
            cursor.close()
            connection.close()

    # =====================
    # DEPOSIT  (atomic)
    # =====================
    def deposit(self, account_number, amount):
        """Atomic balance increment — no read-modify-write race condition."""
        amount = float(amount)
        if amount <= 0:
            raise ValueError("Deposit amount must be greater than zero.")
        connection = connect_database()
        cursor = connection.cursor()
        try:
            cursor.execute(
                "UPDATE accounts SET balance = balance + %s WHERE account_number = %s",
                (amount, int(account_number))
            )
            if cursor.rowcount == 0:
                raise ValueError(f"Account {account_number} not found.")
            connection.commit()
            cursor.execute(
                "SELECT balance FROM accounts WHERE account_number = %s",
                (int(account_number),)
            )
            return float(cursor.fetchone()[0])
        except Exception as e:
            connection.rollback()
            raise e
        finally:
            cursor.close()
            connection.close()

    # =====================
    # WITHDRAW  (atomic)
    # =====================
    def withdraw(self, account_number, amount):
        """Reads balance and subtracts within the same connection."""
        amount = float(amount)
        if amount <= 0:
            raise ValueError("Withdrawal amount must be greater than zero.")
        connection = connect_database()
        cursor = connection.cursor()
        try:
            cursor.execute(
                "SELECT balance FROM accounts WHERE account_number = %s",
                (int(account_number),)
            )
            row = cursor.fetchone()
            if row is None:
                raise ValueError(f"Account {account_number} not found.")
            current = float(row[0])
            if amount > current:
                raise ValueError(
                    f"Insufficient funds. Requested: {amount:.2f}, Available: {current:.2f}"
                )
            cursor.execute(
                "UPDATE accounts SET balance = balance - %s WHERE account_number = %s",
                (amount, int(account_number))
            )
            connection.commit()
            return current - amount
        except Exception as e:
            connection.rollback()
            raise e
        finally:
            cursor.close()
            connection.close()
