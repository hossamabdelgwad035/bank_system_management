from tkinter import *
from gui.customer_window import open_customer_window
from gui.account_window  import open_account_window


def open_dashboard():

    window = Tk()
    window.title("Bank Management System")
    window.geometry("500x400")

    Label(
        window,
        text="Bank Management System",
        font=("Arial", 20)
    ).pack(pady=20)

    Button(
        window,
        text="Customer Management",
        width=22, height=2,
        command=open_customer_window
    ).pack(pady=10)

    Button(
        window,
        text="Bank Operations",
        width=22, height=2,
        command=open_account_window
    ).pack(pady=10)

    window.mainloop()
