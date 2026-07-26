import sqlite3

from config import DB_PATH

connection = sqlite3.connect(DB_PATH, check_same_thread=False)


# create two tables for storage
def create_recipes_table():
    with connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS recipes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                ingredients TEXT NOT NULL,
                instructions TEXT NOT NULL
            )
        """)

def create_meal_plans_table():
    with connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS meal_plans (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                recipes TEXT NOT NULL
            )
        """)