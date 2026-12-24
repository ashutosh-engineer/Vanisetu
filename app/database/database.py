import mysql.connector
from mysql.connector import Error
from dotenv import load_dotenv
from flask import Blueprint
load_dotenv()
import os

def get_connection():
    try:
        connection = mysql.connector.connect(
            host=os.getenv("DB_HOST", "localhost"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            port=int(os.getenv("DB_PORT", "3306")),
        )

        if connection.is_connected():
            print("Database connected successfully")
            return connection
    except Error as e:
        print(f"The Error is:{e}")
    return None
