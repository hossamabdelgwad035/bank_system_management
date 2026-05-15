from tkinter import *
from tkinter import messagebox
from services.account_service import AccountService

service = AccountService()


def open_account_window():

    win = Toplevel()
    win.title("Bank Operations")
    win.geometry("400x420")

    # =====================
    # CUSTOMER ID
    # =====================
    Label(win, text="Customer ID").pack(pady=(15, 0))
    customer_id_entry = Entry(win)
    customer_id_entry.pack()

    # =====================
    # ACCOUNT NUMBER
    # =====================
    Label(win, text="Account Number").pack(pady=(10, 0))
    account_entry = Entry(win)
    account_entry.pack()

    # =====================
    # AMOUNT
    # =====================
    Label(win, text="Amount").pack(pady=(10, 0))
    amount_entry = Entry(win)
    amount_entry.pack()

    # =====================
    # CREATE ACCOUNT
    # =====================
    def create_account():
        customer_id = customer_id_entry.get().strip()

        if not customer_id:
            messagebox.showerror("Error", "Customer ID required")
            return

        if not customer_id.isdigit():
            messagebox.showerror("Error", "Customer ID must be a number")
            return

        result = service.create_account(int(customer_id))
        messagebox.showinfo("Result", result)

    # =====================
    # DEPOSIT
    # =====================
    def deposit():
        account_number = account_entry.get().strip()
        amount         = amount_entry.get().strip()

        if not account_number or not amount:
            messagebox.showerror("Error", "Fill all fields")
            return

        if not account_number.isdigit():
            messagebox.showerror("Error", "Account Number must be a number")
            return

        # FIX: amount was passed as raw string → TypeError crash in service layer.
        #      Cast to float here at the GUI boundary before sending to service.
        try:
            amount_float = float(amount)
        except ValueError:
            messagebox.showerror("Error", "Amount must be a valid number")
            return

        result = service.deposit(int(account_number), amount_float)
        messagebox.showinfo("Result", result)

    # =====================
    # WITHDRAW
    # =====================
    def withdraw():
        account_number = account_entry.get().strip()
        amount         = amount_entry.get().strip()

        if not account_number or not amount:
            messagebox.showerror("Error", "Fill all fields")
            return

        if not account_number.isdigit():
            messagebox.showerror("Error", "Account Number must be a number")
            return

        # FIX: same string-cast bug as deposit
        try:
            amount_float = float(amount)
        except ValueError:
            messagebox.showerror("Error", "Amount must be a valid number")
            return

        result = service.withdraw(int(account_number), amount_float)
        messagebox.showinfo("Result", result)

    # =====================
    # BUTTONS
    # =====================
    Button(win, text="Create Account", width=20, command=create_account).pack(pady=8)
    Button(win, text="Deposit",        width=20, command=deposit).pack(pady=4)
    Button(win, text="Withdraw",       width=20, command=withdraw).pack(pady=4)
