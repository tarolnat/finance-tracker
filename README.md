# finance-tracker

# How to Use the Personal Finance Tracker App
Getting Started
Run python main.py in the finance tracker folder. On first run, a demo user is created: email demo@example.com, password password123. Log in with those, or register your own account.

Main Menu
After logging in, you pick options by typing a number. Every action returns you here until you log out or exit.

Simulate Incoming Deposit
Records money coming in, like a salary. Enter the amount, and the app suggests splitting it 30% savings, 50% needs, 20% wants. Accept the defaults or type your own, confirm, and the money is added to your savings, checking, and e-wallet accounts as three income entries.

View Accounts
Shows a table of all your accounts with ID, name, type, balance, and currency. Use this to check balances and note account IDs for other actions.

Log Expense
Records money you spent. Pick the account by ID, enter the amount, a description, and a category. The app saves it and subtracts from that account's balance. Overspending only warns, it does not block.

View Expense Log
Lets you browse past expenses. Filter by all, this month, category, account, or search description. Shows a table with date, amount, account, category, description, status, and a running total. Enter an ID for full details on one expense.

Transfer Between Accounts
Moves money from one account to another. Pick source and destination by ID, enter the amount, add an optional note, confirm. The app checks funds and that the accounts differ, then updates both balances and records the transfer in both histories.

Simulate Cash Withdrawal
Records taking cash out, like an ATM. Pick the account, enter the amount, optionally add a fee, confirm. The app checks your balance covers both, subtracts the total, and records two expense rows: one for the cash, one for the fee.

Manage Savings Goals
Plan and track things you are saving for. You see existing goals with progress percentages. You can add a new goal (name, target, deadline), contribute to a goal by ID, or delete a goal by ID. Deleting warns twice if money is already saved, because that progress is discarded and not refunded.

View Notifications
Shows recent alerts like account added, goal deleted, transfer made, or cash withdrawn. Unread ones have a bullet point. You can mark all as read.

Add New Account
Creates a new account to track, like another bank, credit card, or cash wallet. Enter a name, pick a type, enter the starting balance. It appears immediately in View Accounts and works with all other features.

Delete Account
Removes an account by ID. Blocked if the account already has transactions, to protect your history. Best practice is to leave old accounts and just stop using them.

Logging Out and Exiting
Log out to return to the welcome screen for another user. Exit to close the app. All data saves automatically on every change, so nothing is lost.

Things to Keep in Mind
Data is stored in finance_tracker.db inside the storage folder and persists between sessions. Only Philippine pesos are supported. There is no budget menu yet. Expenses cannot be edited or undone once logged, so double-check before confirming. The demo user is for testing; register your own account for real use.

Simple Daily Routine
Open the app daily and log that day's expenses. Record any income with Simulate Incoming Deposit and let it split 30/50/20. Record transfers and withdrawals too. Check View Accounts to confirm balances match reality. Weekly, open View Expense Log filtered by this month to see where money is going. Monthly, contribute to savings goals and review notifications. That is enough to keep accurate records with minimal effort.

If Something Goes Wrong
If the app will not start, confirm you are in the correct folder with all subfolders and files present. Forgotten passwords cannot be reset, so register a new account or reset the database manually. Wrong expenses cannot be deleted, so log a correcting income entry with a note instead. If balances look off, use View Expense Log and View Accounts together to trace what happened, then correct with a transfer or adjusted entry.
