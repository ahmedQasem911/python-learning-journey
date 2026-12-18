# Transactions Analyzer
# ---------------------
# A simple program that converts a list of transactions from cents to dollars,
# separates deposits from withdrawals, and prints statistics about them.
#
# How it works:
#     1. Stores the transactions as a list of integers in cents, which avoids
#        decimal issues in the raw data.
#     2. Converts each amount to dollars by dividing by 100, then sorts the
#        list from the most negative to the most positive.
#     3. Splits the transactions into deposits (zero or positive) and
#        withdrawals (negative).
#     4. Converts the withdrawals to positive values with a helper function.
#        Because the list was sorted first, the first five withdrawals are the
#        largest ones.
#     5. Calculates the average deposit and average withdrawal, converted to
#        whole numbers with int().
#     6. Calculates the final balance by summing all transactions.
#
# Concepts practiced:
#     - Lists and list slicing
#     - List comprehensions with and without conditions
#     - Sorting a list with sort()
#     - Functions with parameters and return values
#     - Built-in functions (sum, len, int)
#     - Arithmetic operations and type conversion
#     - Conditional logic inside comprehensions
#     - Printing results step by step

transactions_in_cents = [
    1000,
    -450,
    7500,
    -3475,
    13000,
    -8150,
    25000,
    -850,
    0,
    -1125,
    -600,
    102550,
    -25025,
    6500,
    -3850,
    -2500,
    1875,
    4000,
]

print("Transactions (cents):")
print(transactions_in_cents)

transactions = [transaction / 100 for transaction in transactions_in_cents]

print("Transactions:")
print(transactions)

transactions.sort()

print("Transactions (sorted):")
print(transactions)

deposits = [transaction for transaction in transactions if transaction >= 0]
withdrawals = [transaction for transaction in transactions if transaction < 0]

print("Deposits:")
print(deposits)

print("Withdrawals:")
print(withdrawals)


def invert_negative_num(negative_num):
    positive_num = negative_num * -1
    return positive_num


withdrawals = [invert_negative_num(withdrawal) for withdrawal in withdrawals]

print("Withdrawals (positive values):")
print(withdrawals)

largest_withdrawals = withdrawals[:5]

print("Largest Withdrawals:")
print(largest_withdrawals)

average_deposit = sum(deposits) / len(deposits)
average_deposit = int(average_deposit)

average_withdrawal = sum(withdrawals) / len(withdrawals)
average_withdrawal = int(average_withdrawal)

print("Average Deposit (int):")
print(average_deposit)
print("Average Withdrawal (int):")
print(average_withdrawal)

balance = sum(transactions)

print("Balance:")
print(balance)
