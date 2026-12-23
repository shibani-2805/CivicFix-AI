import sqlite3

def get_db_connection():
    conn = sqlite3.connect("civicfix.db")
    conn.row_factory = sqlite3.Row
    return conn


def create_table():
    conn = get_db_connection()

    with open("database/schema.sql", "r") as file:
        conn.executescript(file.read())

    conn.close()
