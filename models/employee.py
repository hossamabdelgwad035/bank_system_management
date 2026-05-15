from models.person import Person


class Employee(Person):
    """
    FIX: This file was completely missing from the project.
         receptionist.py imports Employee, so its absence caused an
         ImportError that crashed the entire models package on startup.
    """

    def __init__(self, full_name, phone, email, employee_id):
        super().__init__(full_name, phone, email)
        self.__employee_id = employee_id

    def get_employee_id(self):
        return self.__employee_id
