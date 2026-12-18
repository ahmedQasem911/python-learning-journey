# Personal Finance Tracker
# ------------------------
# A simple menu-driven program that stores a list of transactions and lets the
# user view them, summarize them, and analyze them until they choose to exit.
#
# How it works:
#     1. Stores the transactions as a list of tuples, each holding an amount
#        and a description. Positive amounts are deposits, negative amounts
#        are withdrawals.
#     2. Shows a menu inside a while loop and reads the user's choice.
#     3. Option 1 prints every transaction with the amounts aligned in a
#        formatted column.
#     4. Option 2 separates deposits from withdrawals, then prints the total
#        deposits, total withdrawals, and current balance.
#     5. Option 3 sorts the transactions to find the largest withdrawal and
#        largest deposit, then calculates the average deposit and average
#        withdrawal (using 0 if there are none).
#     6. Option 4 prints a goodbye message and exits the loop, and any other
#        input prints an invalid selection message.
#
# Concepts practiced:
#     - Lists of tuples and tuple indexing
#     - List comprehensions with conditions
#     - Functions with parameters
#     - Sorting a list with sort()
#     - Built-in functions (sum, len, abs)
#     - While loops with break
#     - User input with input()
#     - Conditional logic (if / elif / else)
#     - String formatting with f-strings (alignment, commas, decimals)

data = [
    (749.17, "Investment Return"),
    (-11.54, "Utilities"),
    (-247.58, "Online Shopping"),
    (981.17, "Investment Return"),
    (-410.65, "Rent"),
    (310.60, "Rent"),
    (563.70, "Gift"),
    (220.79, "Salary"),
    (-49.85, "Car Maintenance"),
    (308.49, "Salary"),
    (-205.55, "Car Maintenance"),
    (870.64, "Salary"),
    (-881.51, "Utilities"),
    (518.14, "Salary"),
    (-264.66, "Groceries"),
]


def print_transactions(transactions):
    for transaction in transactions:
        amount = transaction[0]
        statement = transaction[1]
        print(f"{amount:>10,.2f}  |  {statement}")


def print_summary(transactions):
    deposits = [transaction[0] for transaction in transactions if transaction[0] >= 0]
    withdrawals = [transaction[0] for transaction in transactions if transaction[0] < 0]
    total_deposited = sum(deposits)
    total_withdrawn = sum(withdrawals)
    balance = total_deposited + total_withdrawn
    print("\n========== FINANCIAL SUMMARY ==========")
    print(f"Total Deposits:     ${total_deposited:.2f}")
    print(f"Total Withdrawals:  ${abs(total_withdrawn):.2f}")
    print(f"Current Balance:    ${balance:.2f}")
    print("=" * 40)


def analyze_transactions(transactions):
    transactions.sort()
    largest_withdrawal = transactions[0]
    largest_deposit = transactions[-1]
    deposits = [transaction[0] for transaction in transactions if transaction[0] >= 0]
    withdrawals = [transaction[0] for transaction in transactions if transaction[0] < 0]
    total_deposit = sum(deposits)
    total_withdrawals = sum(withdrawals)
    if len(deposits) > 0:
        average_deposit = total_deposit / len(deposits)
    else:
        average_deposit = 0
    if len(withdrawals) > 0:
        average_withdrawal = total_withdrawals / len(withdrawals)
    else:
        average_withdrawal = 0
    print("\n========== TRANSACTION ANALYSIS ==========")
    print(
        f"Largest Withdrawal: ${abs(largest_withdrawal[0]):.2f} ({largest_withdrawal[1]})"
    )
    print(f"Largest Deposit:    ${largest_deposit[0]:.2f} ({largest_deposit[1]})")
    print(f"Average Deposit:    ${average_deposit:.2f}")
    print(f"Average Withdrawal: ${abs(average_withdrawal):.2f}")
    print("=" * 43)


while True:
    print("\n========== PERSONAL FINANCE TRACKER ==========")
    print("How can I help you today?\n")
    print("[1] View All Transactions")
    print("[2] View Financial Summary")
    print("[3] Analyze Transactions")
    print("[4] Exit")

    choice = input("\nPlease select an option (1-4): ")

    if choice == "1":
        print_transactions(data)
    elif choice == "2":
        print_summary(data)
    elif choice == "3":
        analyze_transactions(data)
    elif choice == "4":
        print("\nThank you for using Personal Finance Tracker. Goodbye!")
        break
    else:
        print("\nInvalid selection. Please choose an option from 1 to 4.")
