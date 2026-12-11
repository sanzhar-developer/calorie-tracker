import os
import dotenv
import psycopg2
dotenv.load_dotenv(override=True)
def get_db_connection():
    try:
        conn = psycopg2.connect(
            dbname=os.getenv("DB_NAME"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            host=os.getenv("DB_HOST"),
            port=os.getenv("DB_PORT")
        )
        return conn
    except Exception as e:
        print(f"Error connecting to the database: {e}")
        return None

start = get_db_connection()
if start is None:
    print("Database connection failed. Please check your configuration.")
else:
    print("Database connection established successfully.")
