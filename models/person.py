class Person:

    def __init__(self, full_name, phone, email):
        self.__full_name = full_name
        self.__phone = phone
        self.__email = email

    def get_full_name(self):
        return self.__full_name

    def get_phone(self):
        return self.__phone

    def get_email(self):
        return self.__email
