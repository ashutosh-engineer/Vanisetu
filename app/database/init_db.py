from database import get_connection


def create_data_models():
    # If db is connected and as well as 
    connection = get_connection()
    if connection is None:
        raise RuntimeError("Could not connect to MySQL.")

    cursor = connection.cursor()
    try:
        cursor.execute("CREATE DATABASE IF NOT EXISTS vaanisetu")
        cursor.execute("USE vaanisetu")

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS family_members (
                id INT AUTO_INCREMENT PRIMARY KEY,
                name VARCHAR(100) NOT NULL,
                relation VARCHAR(50) NOT NULL,
                language VARCHAR(50) NOT NULL
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS call_logs (
                id INT AUTO_INCREMENT PRIMARY KEY,
                member_id INT NOT NULL,
                transcript TEXT,
                summary TEXT,
                priority_score DECIMAL(5, 2),
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (member_id) REFERENCES family_members(id)
            )
        """)
    finally:
        cursor.close()
        connection.close()


