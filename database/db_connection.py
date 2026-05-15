import mysql.connector
from mysql.connector import Error


def connect_database():
    """
    Establish and return a MySQL connection to bank_system.
    Raises a clear ConnectionError on failure instead of a raw traceback.
    """
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",          # Change to your MySQL password
            database="bank_system"
        )
        return connection
    except Error as e:
        raise ConnectionError(
            f"Unable to connect to MySQL database 'bank_system': {e}"
        )
