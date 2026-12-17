import psycopg2
from config.config import DB_CONFIG


def connect_db():
    try:
        connection = psycopg2.connect(**DB_CONFIG)

        print("PostgreSQL connection successful!")

        return connection

    except psycopg2.Error as error:
        print("PostgreSQL connection error:", error)

        return None


if __name__ == "__main__":
    connection = connect_db()

    if connection:
        connection.close()
        print("Database connection closed.")