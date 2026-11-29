import sqlite3
import os

DB_FILE = os.path.join(os.path.dirname(__file__), "finance_tracker.db")

def get_connection():
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_connection()
    cur = conn.cursor()

    # Users table
    cur.execute('''CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        email TEXT UNIQUE,
        password_hash TEXT,
        preferred_currency_code TEXT
    );''')

    # Accounts
    cur.execute('''CREATE TABLE IF NOT EXISTS accounts (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        name TEXT,
        type TEXT,
        balance REAL,
        currency_code TEXT,
        FOREIGN KEY(user_id) REFERENCES users(id)
    );''')

    # Categories
    cur.execute('''CREATE TABLE IF NOT EXISTS categories (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        parent_id INTEGER,
        color TEXT
    );''')

    # Merchants
    cur.execute('''CREATE TABLE IF NOT EXISTS merchants (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        category_id INTEGER,
        invoice_details TEXT
    );''')

    # Transactions
    cur.execute('''CREATE TABLE IF NOT EXISTS transactions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        account_id INTEGER,
        date TEXT,
        amount REAL,
        type TEXT,
        category_id INTEGER,
        merchant_id INTEGER,
        description TEXT,
        status TEXT
    );''')

    # Transfers
    cur.execute('''CREATE TABLE IF NOT EXISTS transfers (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        source_account_id INTEGER,
        destination_account_id INTEGER,
        amount REAL,
        date TEXT,
        details TEXT,
        executed INTEGER
    );''')

    # Budgets
    cur.execute('''CREATE TABLE IF NOT EXISTS budgets (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        category_id INTEGER,
        month INTEGER,
        year INTEGER,
        limit_amount REAL,
        current_spending REAL
    );''')

    # SavingsGoals
    cur.execute('''CREATE TABLE IF NOT EXISTS savings_goals (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        name TEXT,
        target_amount REAL,
        current_amount REAL,
        deadline TEXT
    );''')

    # IncomeAllocations
    cur.execute('''CREATE TABLE IF NOT EXISTS income_allocations (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        transaction_id INTEGER,
        savings_amount REAL,
        needs_amount REAL,
        wants_amount REAL,
        confirmed INTEGER
    );''')

    # Notifications
    cur.execute('''CREATE TABLE IF NOT EXISTS notifications (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        type TEXT,
        message TEXT,
        related_entity_id INTEGER,
        status TEXT,
        created_at TEXT
    );''')

    conn.commit()
    conn.close()
