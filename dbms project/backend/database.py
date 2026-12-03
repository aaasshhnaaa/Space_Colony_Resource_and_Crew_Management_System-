import mysql.connector
import os
from dotenv import load_dotenv

# Find the .env file inside the backend folder
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
load_dotenv(os.path.join(BASE_DIR, ".env"))

def get_connection():
    connection = mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME"),
        port=int(os.getenv("DB_PORT", 3306))
    )
    return connection


if __name__ == "__main__":
    try:
        connection = get_connection()
        print("SUCCESS! MySQL Database Connected!")
        connection.close()

    except Exception as error:
        print("Connection failed:", error)