import mysql.connector
from mysql.connector import Error
from dotenv import load_dotenv
load_dotenv()
import os

def get_connection():
    try:
        connection = mysql.connector.connect(
            host= "localhost",
            user="root",
            password=os.getenv("DATABSE_PASSWORD"),
            port=3306
        )

        if connection.is_connnected():
            print("Databse Connected Sucesfully")
            return connection
    except Error as e:
        print(f"The Error is:{e}")
    return None