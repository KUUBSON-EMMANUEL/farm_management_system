# database.py - Sets up and manages the SQLite database

import sqlite3

DB_NAME = "farm.db"

def get_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row  # Returns rows as dictionaries
    return conn

def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    # Users table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL,
            role TEXT NOT NULL
        )
    ''')

    # Produce table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS produce (
            id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            quantity REAL NOT NULL,
            price_per_kg REAL NOT NULL,
            harvest_date TEXT NOT NULL
        )
    ''')

    # Sales table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS sales (
            id TEXT PRIMARY KEY,
            produce_id TEXT NOT NULL,
            produce_name TEXT NOT NULL,
            customer_name TEXT NOT NULL,
            quantity_sold REAL NOT NULL,
            price_per_kg REAL NOT NULL,
            total REAL NOT NULL,
            date TEXT NOT NULL
        )
    ''')

    # Expenses table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS expenses (
            id TEXT PRIMARY KEY,
            category TEXT NOT NULL,
            description TEXT NOT NULL,
            amount REAL NOT NULL,
            date TEXT NOT NULL
        )
    ''')

    # Customers table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS customers (
            id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            phone TEXT NOT NULL,
            location TEXT NOT NULL
        )
    ''')

    # Insert default users if they don't exist
    default_users = [
        ("admin", "admin123", "admin"),
        ("owner", "owner123", "owner"),
        ("worker", "worker123", "worker"),
    ]
    for username, password, role in default_users:
        cursor.execute('''
            INSERT OR IGNORE INTO users (username, password, role)
            VALUES (?, ?, ?)
        ''', (username, password, role))

    conn.commit()
    conn.close()
    print("✅ Database initialized successfully!")