from database.database_handler import DatabaseHandler


class CustomerService:

    def __init__(self):
        self.db = DatabaseHandler()

    # =====================
    # CREATE
    # =====================
    def add_customer(self, full_name, phone, email, password):
        """
        FIX: The original method called db.add_customer() but discarded its
             return value, so the caller (GUI) could never get the new
             customer_id. Now we return it alongside the status message.

        Returns
        -------
        tuple  (message: str, customer_id: int)
        """
        customer_id = self.db.add_customer(full_name, phone, email, password)
        return "Customer Added Successfully", customer_id

    # =====================
    # READ
    # =====================
    def get_all_customers(self):
        return self.db.get_customers()

    # =====================
    # UPDATE
    # =====================
    def update_customer(self, customer_id, name, phone, email):
        self.db.update_customer(customer_id, name, phone, email)
        return "Updated Successfully"

    # =====================
    # DELETE
    # =====================
    def delete_customer(self, customer_id):
        self.db.delete_customer(customer_id)
        return "Deleted Successfully"
