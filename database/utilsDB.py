from database.connection import DatabaseConnection

class AuthenticationQueries:

    @staticmethod
    def getUserData(email: str):

        db_config = cursor = None

        try:

            db_config = DatabaseConnection()
            cursor = db_config.cursor(dictionary = True)

            query = "SELECT * FROM users WHERE email = %s"

            cursor.execute(query, (email,))

            user = cursor.fetchone()

            return user

        except Exception as e:
            print("Database error:", e)
            raise 

        finally:
            if cursor:
                cursor.close()

            if db_config:
                db_config.close()

    @staticmethod
    def createUserAccount(name:str,email:str,password:str):

        db_config = cursor = None

        try:
            db_config = DatabaseConnection()
            cursor = db_config.cursor()
            query = "INSERT INTO users(name,email,hashpassword) VALUES(%s,%s,%s)"
            cursor.execute(query,(name,email,password))
            db_config.commit()
            return "Successfully created user account"

        except Exception as e:
            return f"Something wrong in \
                        database.utilsDB.AuthenticationQueries.createUserAccount(): {e}"

        finally:
            if cursor:
                cursor.close()
            if db_config:
                db_config.close()