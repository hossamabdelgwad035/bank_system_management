from models.person import Person


class Customer(Person):

    def __init__(self, full_name, phone, email, password):
        super().__init__(full_name, phone, email)
        self.__password = password

    def get_password(self):
        return self.__password
