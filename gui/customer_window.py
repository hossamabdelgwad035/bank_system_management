from tkinter import *
from tkinter import ttk, messagebox

from database.database_handler import DatabaseHandler
from services.customer_service import CustomerService

db      = DatabaseHandler()
service = CustomerService()

tree = None


# =========================
# LOAD DATA
# =========================
def load_customers():
    tree.delete(*tree.get_children())
    customers = db.get_customers()
    for c in customers:
        # columns: customer_id, full_name, phone, email, (password skipped), created_at
        tree.insert("", "end", values=(c[0], c[1], c[2], c[3]))


# =========================
# ADD CUSTOMER
# =========================
def add_customer():
    if name_entry.get() == "" or phone_entry.get() == "":
        messagebox.showerror("Error", "Please fill required fields")
        return

    # FIX: service.add_customer() now returns (message, customer_id).
    #      Previously the return value was fully ignored, so the GUI never
    #      knew the new customer_id and could not pass it to create_account.
    message, customer_id = service.add_customer(
        name_entry.get(),
        phone_entry.get(),
        email_entry.get(),
        password_entry.get()
    )

    messagebox.showinfo(
        "Success",
        f"{message}\nAssigned Customer ID: {customer_id}"
    )
    load_customers()


# =========================
# UPDATE CUSTOMER
# =========================
def update():
    if id_entry.get() == "":
        messagebox.showerror("Error", "Please enter Customer ID")
        return

    result = service.update_customer(
        int(id_entry.get()),
        name_entry.get(),
        phone_entry.get(),
        email_entry.get()
    )
    messagebox.showinfo("Update", result)
    load_customers()


# =========================
# DELETE CUSTOMER
# =========================
def delete():
    if id_entry.get() == "":
        messagebox.showerror("Error", "Please enter Customer ID")
        return

    result = service.delete_customer(int(id_entry.get()))
    messagebox.showinfo("Delete", result)
    load_customers()


# =========================
# VIEW CUSTOMERS
# =========================
def view_customers():
    global tree

    view_window = Toplevel()
    view_window.title("Customers List")
    view_window.geometry("600x400")

    tree = ttk.Treeview(
        view_window,
        columns=("ID", "Name", "Phone", "Email"),
        show="headings"
    )
    tree.heading("ID",    text="ID")
    tree.heading("Name",  text="Name")
    tree.heading("Phone", text="Phone")
    tree.heading("Email", text="Email")

    tree.pack(fill=BOTH, expand=True)
    load_customers()


# =========================
# MAIN WINDOW
# =========================
def open_customer_window():
    global name_entry, phone_entry, email_entry, password_entry, id_entry

    win = Toplevel()
    win.title("Customer Management")
    win.geometry("400x520")

    Label(win, text="Customer ID").pack(pady=(15, 0))
    id_entry = Entry(win)
    id_entry.pack()

    Label(win, text="Full Name").pack(pady=(10, 0))
    name_entry = Entry(win)
    name_entry.pack()

    Label(win, text="Phone").pack(pady=(10, 0))
    phone_entry = Entry(win)
    phone_entry.pack()

    Label(win, text="Email").pack(pady=(10, 0))
    email_entry = Entry(win)
    email_entry.pack()

    Label(win, text="Password").pack(pady=(10, 0))
    password_entry = Entry(win, show="*")
    password_entry.pack()

    Button(win, text="Add Customer",    width=20, command=add_customer).pack(pady=8)
    Button(win, text="Update Customer", width=20, command=update).pack(pady=4)
    Button(win, text="Delete Customer", width=20, command=delete).pack(pady=4)
    Button(win, text="View Customers",  width=20, command=view_customers).pack(pady=4)
