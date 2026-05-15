from models.employee import Employee
from data_structures.data_structures import customer_queue


class Receptionist(Employee):

    def __init__(self, full_name, phone, email, employee_id):
        super().__init__(full_name, phone, email, employee_id)

    def add_customer_to_queue(self, customer_name):
        customer_queue.put(customer_name)

    def serve_customer(self):
        if customer_queue.empty():
            return "No Customers In Queue"
        return customer_queue.get()
