from database.connection import DatabaseConnection

def create_table():
    try:
        db_config = DatabaseConnection()
        cursor = db_config.cursor()


        users_table_query = """
                                CREATE TABLE IF NOT EXISTS users (
                                userid BIGINT AUTO_INCREMENT PRIMARY KEY,
                                name VARCHAR(100) NOT NULL,
                                email VARCHAR(150) NOT NULL UNIQUE,
                                hashpassword VARCHAR(255) NOT NULL,
                                dob DATE, gender VARCHAR(20),
                                qualification VARCHAR(200),
                                interests JSON,
                                class_name VARCHAR(50),
                                subject VARCHAR(100),
                                marks DECIMAL(6,2),
                                role ENUM('admin', 'student') DEFAULT 'student',
                                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                            );
                            """



        files_table_query = """
                            CREATE TABLE IF NOT EXISTS files (
                            fileid BIGINT AUTO_INCREMENT PRIMARY KEY,
                            userid BIGINT NOT NULL,
                            filename VARCHAR(255) NOT NULL,
                            uniquefilename VARCHAR(255) NOT NULL,
                            filepath VARCHAR(500) NOT NULL,
                            mimetype VARCHAR(100) NOT NULL,
                            filesize BIGINT,
                            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                            FOREIGN KEY (userid) 
                            REFERENCES users(userid) 
                            ON DELETE CASCADE
                            );
                            """
        cursor.execute(users_table_query)
        cursor.execute(files_table_query)

        db_config.commit()
        print("Users table created successfully!")

    except Exception as e:
        print("Table creation failed:",e)

    finally:
        if 'cursor' in locals():
            cursor.close()

        if 'db_config' in locals():
            db_config.close()


if __name__ == "__main__":
    create_table()