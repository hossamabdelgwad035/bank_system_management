class BankAccount:
    """
    In-memory representation of a bank account row.
    FIX: balance is cast to float on init to prevent Decimal/int/float
         type-mixing when MySQL DECIMAL values are passed in from the DB layer.
    """

    def __init__(self, account_number, customer_id, balance=0):
        self.__account_number = account_number
        self.__customer_id    = customer_id
        self.__balance        = float(balance)   # ← ensures consistent numeric type

    def deposit(self, amount):
        self.__balance += float(amount)
        return self.__balance

    def withdraw(self, amount):
        amount = float(amount)
        if amount > self.__balance:
            return "Insufficient Balance"
        self.__balance -= amount
        return self.__balance

    def get_balance(self):
        return self.__balance

    def get_account_number(self):
        return self.__account_number

    def get_customer_id(self):
        return self.__customer_id
