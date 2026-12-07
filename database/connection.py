import mysql.connector as SQLC
import os 
from dotenv import load_dotenv

load_dotenv()

class DatabaseConnection:

    def __init__(self):

        self.db_config  = SQLC.connect(
            host = os.getenv("DB_HOST"),
            user = os.getenv("DB_USER"),
            password = os.getenv("DB_PASSWORD"),
            database = os.getenv("DB_NAME")
        )

    def cursor(self, dictionary = False):
        return self.db_config.cursor(dictionary=dictionary)

    def commit(self):
        return self.db_config.commit()

    def close(self):
        return self.db_config.close()
