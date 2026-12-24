import mysql.connector
from mysql.connector import Error
from dotenv import load_dotenv
load_dotenv()
import os

def get_connection():
    try:
        connection = mysql.connector.connect(
            host= os.getenv("DB_host"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            port=os.getenv("DB_USER")
        )

        if connection.is_connnected():
            print("Databse Connected Sucesfully")
            return connection
    except Error as e:
        print(f"The Error is:{e}")
    return None