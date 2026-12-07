
from database.connection import DatabaseConnection

try:
    db = DatabaseConnection()

    print("MySQL Connected Successfully!")

    db.close()

except Exception as e:
    print("Database Connection Failed:", e)
