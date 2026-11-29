import sys
import getpass
from datetime import date, datetime
from models.currency import Currency
from models.user import User
from models.account import Account
from models.category import Category
from models.merchant import Merchant
from models.transaction import Transaction
from models.transfer import Transfer
from models.budget import Budget
from models.savingsgoal import SavingsGoal
from models.incomeallocation import IncomeAllocation
from models.notification import Notification
from storage.database import init_db, get_connection
from services.notification_service import NotificationService
from services.allocation_service import AllocationService
from cli.menu import Menu
from cli.display import print_banner, print_table
from cli.validators import input_float, input_int
import hashlib

# Globals
current_user: User = None
conn = None

def seed_demo_data():
    # Seed categories if none exist
    c = conn.cursor()
    c.execute("SELECT COUNT(*) FROM categories")
    count = c.fetchone()[0]
    if count == 0:
        print("Seeding default categories...")
        default_cats = [
            ("Food", None, "yellow"),
            ("Transport", None, "blue"),
            ("Utilities", None, "red"),
            ("Entertainment", None, "magenta"),
            ("Savings", None, "green"),
            ("Needs", None, "cyan"),
            ("Wants", None, "white"),
        ]
        c.executemany(
            "INSERT INTO categories (name, parent_id, color) VALUES (?, ?, ?)",
            default_cats
        )
        conn.commit()

    # Seed a sample user and accounts if none exist
    c.execute("SELECT COUNT(*) FROM users")
    if c.fetchone()[0] == 0:
        print("Seeding a sample user and accounts for demo...")
        # Create user
        ph_currency = Currency()
        password = "password123"
        password_hash = hashlib.sha256(password.encode()).hexdigest()
        c.execute("INSERT INTO users (name, email, password_hash, preferred_currency_code) VALUES (?, ?, ?, ?)",
                  ("Demo User", "demo@example.com", password_hash, ph_currency.code))
        user_id = c.lastrowid
        # Accounts
        accounts = [
            (user_id, "Checking Account", "Checking", 20000.0, "PHP"),
            (user_id, "Savings Account", "Savings", 5000.0, "PHP"),
            (user_id, "E-Wallet", "E-Wallet", 1500.0, "PHP"),
        ]
        c.executemany("INSERT INTO accounts (user_id, name, type, balance, currency_code) VALUES (?, ?, ?, ?, ?)", accounts)
        conn.commit()
        print("\nDemo user created:\nEmail: demo@example.com\nPassword: password123\n")

def get_user_by_email(email: str) -> User | None:
    c = conn.cursor()
    c.execute("SELECT * FROM users WHERE email = ?", (email,))
    row = c.fetchone()
    if row:
        return User(id=row["id"], name=row["name"], email=row["email"], password_hash=row["password_hash"], preferred_currency=Currency(row["preferred_currency_code"]))
    return None

def user_login() -> User | None:
    print_banner("User Login")
    email = input("Email: ").strip()
    password = getpass.getpass("Password: ")
    user = get_user_by_email(email)
    if user and user.login(password):
        print(f"Login successful. Welcome back, {user.name}!")
        return user
    print("Invalid email or password.")
    return None

def user_register() -> User | None:
    print_banner("User Registration")
    name = input("Full Name: ").strip()
    email = input("Email: ").strip()
    password = getpass.getpass("Password: ")
    confirm_password = getpass.getpass("Confirm Password: ")
    if password != confirm_password:
        print("Passwords do not match.")
        return None
    existing_user = get_user_by_email(email)
    if existing_user:
        print("Email already registered.")
        return None
    currency = Currency()  # Only PHP for now
    c = conn.cursor()
    password_hash = hashlib.sha256(password.encode()).hexdigest()
    c.execute("INSERT INTO users (name, email, password_hash, preferred_currency_code) VALUES (?, ?, ?, ?)",
              (name, email, password_hash, currency.code))
    conn.commit()
    user_id = c.lastrowid
    user = User(id=user_id, name=name, email=email, password_hash=password_hash, preferred_currency=currency)
    print(f"Registration successful. Welcome, {name}!")
    return user

def load_user_accounts(user: User) -> list[Account]:
    c = conn.cursor()
    c.execute("SELECT * FROM accounts WHERE user_id = ?", (user.id,))
    rows = c.fetchall()
    accounts = []
    for r in rows:
        acc = Account(id=r["id"], user_id=user.id, name=r["name"], type=r["type"], balance=r["balance"], currency=Currency(r["currency_code"]))
        accounts.append(acc)
    return accounts

def simulate_incoming_deposit(user: User) -> None:
    print_banner("Simulate Incoming Deposit")
    amount = input_float("Enter incoming amount: ₱")
    default_savings = amount * 0.3
    default_needs = amount * 0.5
    default_wants = amount - (default_savings + default_needs)
    print(f"Suggested Allocation (Total: ₱{amount:.2f}):")
    print(f"1. Savings: ₱{default_savings:.2f}")
    print(f"2. Needs: ₱{default_needs:.2f}")
    print(f"3. Wants: ₱{default_wants:.2f}")

    # Input custom amounts or accept default
    def custom_amount(prompt, default_val):
        val_str = input(f"{prompt} [default {default_val:.2f}]: ").strip()
        if val_str == "":
            return default_val
        try:
            val = float(val_str)
            if val < 0:
                raise ValueError("Amount must be non-negative")
            return val
        except Exception as e:
            print("Invalid input. Please enter a number.")
            return custom_amount(prompt, default_val)

    savings_amount = custom_amount("Savings amount (₱)", default_savings)
    needs_amount = custom_amount("Needs amount (₱)", default_needs)
    wants_amount = custom_amount("Wants amount (₱)", default_wants)
    total_alloc = savings_amount + needs_amount + wants_amount

    if abs(total_alloc - amount) > 0.01:
        print(f"The total allocated (₱{total_alloc:.2f}) does not match the incoming amount (₱{amount:.2f}). Allocation aborted.")
        return

    confirm = input(f"Confirm allocation? (Y/N): ").strip().lower()
    if confirm != 'y':
        print("Allocation cancelled.")
        return

    # Save transaction and allocations, deposit funds to appropriate accounts
    c = conn.cursor()
    today = date.today().isoformat()
    # Income transaction record for needs+want - to checking or wallet account
    # Savings amount to savings account

    # Find accounts by type
    c.execute("SELECT * FROM accounts WHERE user_id = ?", (user.id,))
    accounts_rows = c.fetchall()
    savings_acc = None
    checking_acc = None
    wants_acc = None
    for ar in accounts_rows:
        if ar["type"].lower() == "savings":
            savings_acc = Account(ar["id"], user.id, ar["name"], ar["type"], ar["balance"], Currency(ar["currency_code"]))
        elif ar["type"].lower() == "checking":
            checking_acc = Account(ar["id"], user.id, ar["name"], ar["type"], ar["balance"], Currency(ar["currency_code"]))
        elif ar["type"].lower() == "e-wallet":
            wants_acc = Account(ar["id"], user.id, ar["name"], ar["type"], ar["balance"], Currency(ar["currency_code"]))

    if not savings_acc:
        print("No savings account found. Allocation aborted.")
        return
    # Use checking if needs_amount > 0 else e-wallet for wants or checking matching needs+wants
    if not checking_acc:
        print("No checking account found. Allocation aborted.")
        return

    # Create income transactions and deposits accordingly

    # Savings transaction
    c.execute(
        "INSERT INTO transactions (account_id, date, amount, type, category_id, merchant_id, description, status) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
        (savings_acc.id, today, savings_amount, "INCOME", get_category_id("Savings"), None, "Savings allocation", "COMPLETED"))
    # Deposit to savings account balance
    c.execute("UPDATE accounts SET balance = balance + ? WHERE id = ?", (savings_amount, savings_acc.id))

    # Needs transaction
    c.execute(
        "INSERT INTO transactions (account_id, date, amount, type, category_id, merchant_id, description, status) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
        (checking_acc.id, today, needs_amount, "INCOME", get_category_id("Needs"), None, "Needs allocation", "COMPLETED"))
    c.execute("UPDATE accounts SET balance = balance + ? WHERE id = ?", (needs_amount, checking_acc.id))

    # Wants transaction (to E-Wallet if present, else to checking)
    wants_account_id = wants_acc.id if wants_acc else checking_acc.id
    c.execute(
        "INSERT INTO transactions (account_id, date, amount, type, category_id, merchant_id, description, status) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
        (wants_account_id, today, wants_amount, "INCOME", get_category_id("Wants"), None, "Wants allocation", "COMPLETED"))
    c.execute("UPDATE accounts SET balance = balance + ? WHERE id = ?", (wants_amount, wants_account_id))

    conn.commit()
    print(f"Funds allocated and deposited successfully.")

def get_category_id(name: str) -> int | None:
    c = conn.cursor()
    c.execute("SELECT id FROM categories WHERE name = ?", (name,))
    row = c.fetchone()
    if row:
        return row["id"]
    return None

def main_menu():
    global current_user
    while True:
        print_banner("Personal Finance Tracker - Main Menu")
        print("1. Simulate Incoming Deposit")
        print("2. View Accounts")
        print("3. Log Expense")
        print("4. Manage Savings Goals")
        print("5. View Notifications")
        print("6. Logout")
        print("0. Exit")
        choice = input("Select an option: ").strip()
        if choice == "1":
            simulate_incoming_deposit(current_user)
        elif choice == "2":
            show_accounts(current_user)
        elif choice == "3":
            log_expense(current_user)
        elif choice == "4":
            manage_savings_goals(current_user)
        elif choice == "5":
            show_notifications(current_user)
        elif choice == "6":
            print("Logging out...")
            current_user = None
            return
        elif choice == "0":
            print("Goodbye!")
            sys.exit(0)
        else:
            print("Invalid choice. Try again.")

def show_accounts(user: User):
    c = conn.cursor()
    c.execute("SELECT * FROM accounts WHERE user_id = ?", (user.id,))
    accounts = c.fetchall()
    if not accounts:
        print("No accounts found.")
        return
    print_banner("Your Accounts")
    data = []
    for a in accounts:
        data.append([a["id"], a["name"], a["type"], f"₱{a['balance']:.2f}", a["currency_code"]])
    print_table(["ID", "Name", "Type", "Balance", "Currency"], data)

def log_expense(user: User):
    c = conn.cursor()
    print_banner("Log Expense")
    # List user's accounts
    c.execute("SELECT * FROM accounts WHERE user_id = ?", (user.id,))
    accounts = c.fetchall()
    if not accounts:
        print("You have no accounts to log expense against.")
        return
    print("Select account:")
    for acc in accounts:
        print(f"{acc['id']}. {acc['name']} (Balance ₱{acc['balance']:.2f})")
    acc_id = input_int("Account ID: ")
    account = next((a for a in accounts if a["id"] == acc_id), None)
    if not account:
        print("Invalid account selected.")
        return
    amount = input_float("Amount (₱): ")
    if amount <= 0:
        print("Amount must be positive.")
        return
    desc = input("Description: ").strip()
    # List categories for expense (we exclude Savings category)
    c.execute("SELECT * FROM categories WHERE name != 'Savings'")
    cats = c.fetchall()
    print("Select category:")
    for cat in cats:
        print(f"{cat['id']}. {cat['name']}")
    cat_id = input_int("Category ID: ")
    valid_cat = next((x for x in cats if x["id"] == cat_id), None)
    if not valid_cat:
        print("Invalid category selected.")
        return
    # For demo purposes merchant is optional - skip for now
    today = date.today().isoformat()
    # Check sufficient balance
    if amount > account["balance"]:
        print("Warning: Insufficient funds for this expense.")
    c.execute("INSERT INTO transactions (account_id, date, amount, type, category_id, merchant_id, description, status) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
              (acc_id, today, amount, "EXPENSE", cat_id, None, desc, "COMPLETED"))
    # Deduct amount from account balance
    new_balance = account["balance"] - amount
    c.execute("UPDATE accounts SET balance = ? WHERE id = ?", (new_balance, acc_id))
    conn.commit()
    print("Expense logged.")

def manage_savings_goals(user: User):
    c = conn.cursor()
    print_banner("Savings Goals Management")
    # List savings goals
    c.execute("SELECT * FROM savings_goals WHERE user_id = ?", (user.id,))
    goals = c.fetchall()
    if goals:
        print("Your Savings Goals:")
        for g in goals:
            deadline = g["deadline"]
            progress = (g["current_amount"] / g["target_amount"]) if g["target_amount"] > 0 else 0
            progress_pct = min(progress * 100, 100)
            print(f"{g['id']}. {g['name']} - Target: ₱{g['target_amount']:.2f}, Saved: ₱{g['current_amount']:.2f}, Deadline: {deadline} ({progress_pct:.1f}%)")
    else:
        print("No savings goals found.")
    print("\nOptions:")
    print("1. Add new savings goal")
    print("2. Add contribution to a goal")
    print("0. Return to main menu")
    choice = input("Choose option: ").strip()
    if choice == "1":
        name = input("Goal Name: ").strip()
        target = input_float("Target Amount (₱): ")
        deadline_str = input("Deadline (YYYY-MM-DD): ").strip()
        try:
            deadline = datetime.strptime(deadline_str, "%Y-%m-%d").date()
        except Exception:
            print("Invalid date format.")
            return
        c.execute("INSERT INTO savings_goals (user_id, name, target_amount, current_amount, deadline) VALUES (?, ?, ?, ?, ?)",
                  (user.id, name, target, 0.0, deadline.isoformat()))
        conn.commit()
        print("Savings goal added.")
    elif choice == "2":
        if not goals:
            print("No goals to contribute to.")
            return
        goal_id = input_int("Enter goal ID to add contribution: ")
        selected_goal = next((g for g in goals if g["id"] == goal_id), None)
        if not selected_goal:
            print("Invalid goal ID.")
            return
        amount = input_float("Contribution amount (₱): ")
        if amount <= 0:
            print("Contribution must be positive.")
            return
        # Add contribution, update DB
        new_amount = selected_goal["current_amount"] + amount
        c.execute("UPDATE savings_goals SET current_amount = ? WHERE id = ?", (new_amount, goal_id))
        conn.commit()
        print("Contribution added.")
    elif choice == "0":
        return
    else:
        print("Invalid option.")

def show_notifications(user: User):
    c = conn.cursor()
    print_banner("Notifications")
    c.execute("SELECT * FROM notifications WHERE user_id = ? ORDER BY created_at DESC LIMIT 20", (user.id,))
    notes = c.fetchall()
    if not notes:
        print("No notifications.")
        return
    for n in notes:
        status = n["status"]
        symbol = "•" if status == "UNREAD" else " "
        print(f"{symbol} [{n['created_at']}] {n['type']}: {n['message']} (Status: {status})")
    mark_all = input("Mark all as read? (Y/N): ").strip().lower()
    if mark_all == 'y':
        c.execute("UPDATE notifications SET status = 'READ' WHERE user_id = ?", (user.id,))
        conn.commit()
        print("All notifications marked as read.")

def main():
    global conn
    global current_user

    init_db()
    conn = get_connection()
    seed_demo_data()

    while True:
        print_banner("Welcome to the Personal Finance Tracker")
        print("1. Login")
        print("2. Register")
        print("0. Exit")
        choice = input("Select an option: ").strip()
        if choice == "1":
            user = user_login()
            if user:
                current_user = user
                current_user.accounts = load_user_accounts(user)
                main_menu()
        elif choice == "2":
            user = user_register()
            if user:
                current_user = user
                current_user.accounts = load_user_accounts(user)
                main_menu()
        elif choice == "0":
            print("Goodbye!")
            sys.exit(0)
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
