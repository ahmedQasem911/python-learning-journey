# Personal Expense Tracker
# ------------------------
# A command-line program that tracks personal expenses in a list and checks
# them against a monthly budget. It is built from small, reusable functions
# and ends with an interactive menu and a final expense summary.
#
# How it works:
#     1. The program starts with a list of expenses and a monthly budget
#        (in EGP).
#     2. Each task is written as a function that receives the expenses list
#        and returns or prints a result.
#     3. The functions are first tested with sample data, including adding new
#        expenses and classifying different amounts.
#     4. An interactive menu then lets the user display expenses, add a new
#        expense, view the total, check the budget, or exit.
#     5. When the user exits, a final summary of expenses and budget status
#        is displayed.
#
# Tasks:
#     - Task 1: Display all expenses with numbering
#     - Task 2: Add a new expense to the list
#     - Task 3: Calculate the total of all expenses
#     - Task 4: Calculate the average expense
#     - Task 5: Find the highest and lowest expenses
#     - Task 6: Check the total against the monthly budget
#     - Task 7: Count expenses above a spending limit
#     - Bonus: Budget percentage used, expense classification
#              (High / Medium / Low), an interactive menu, and a final
#              expense summary
#
# Concepts practiced:
#     - Lists and list methods (append)
#     - Functions with parameters, return values, and docstrings
#     - Reusing existing functions instead of repeating logic
#     - Looping through lists with counters
#     - Finding the maximum and minimum without built-in functions
#     - Conditional logic (if / elif / else)
#     - Edge cases (empty list, division by zero, invalid budget)
#     - Menu-driven programs with while loops and break
#     - User input validation (strip, isdigit)
#     - String formatting with f-strings and multi-line strings

# Initial expenses and monthly budget
expenses = [150, 75, 200, 50, 120, 300, 90]
monthly_budget = 1500


# Task 1 – Display Expenses
def display_expenses(expenses_list):
    """Display all expenses with their corresponding numbers."""

    print("\n========== EXPENSES ==========")

    counter = 1

    # Iterate over the expenses list and display each expense
    for expense in expenses_list:
        print(f"Expense {counter}: {expense} EGP")
        counter += 1

    print("==============================\n")


# Task 2 – Add Expenses
def add_expense(expenses_list, new_expense):
    """Add a new expense to the existing expenses list."""

    # Append the new expense to the original list
    expenses_list.append(new_expense)

    print(f"\n[+] Successfully added {new_expense} EGP to your expenses!")


# Task 3 – Calculate Total Expenses
def calculate_total(expenses_list):
    """Calculate and return the total of all expenses."""

    total = 0

    # Accumulate all expenses using a for loop
    for expense in expenses_list:
        total += expense

    return total


# Task 4 – Calculate Average Expenses
def calculate_average(expenses_list):
    """Calculate and return the average expense."""

    # Check whether the list is empty to avoid division by zero
    if len(expenses_list) == 0:
        return 0

    return sum(expenses_list) / len(expenses_list)


# Task 5 – Find the Highest and Lowest Expenses
def find_highest_expense(expenses_list):
    """Find and return the highest expense."""

    # Handle an empty list before accessing its first element
    if len(expenses_list) == 0:
        return "Your expenses list is empty!"

    # Assume the first expense is the highest initially
    max_expense = expenses_list[0]

    # Compare each expense with the current highest value
    for expense in expenses_list:
        if expense > max_expense:
            max_expense = expense

    return max_expense


def find_lowest_expense(expenses_list):
    """Find and return the lowest expense."""

    # Handle an empty list before accessing its first element
    if len(expenses_list) == 0:
        return "Your expenses list is empty!"

    # Assume the first expense is the lowest initially
    min_expense = expenses_list[0]

    # Compare each expense with the current lowest value
    for expense in expenses_list:
        if expense < min_expense:
            min_expense = expense

    return min_expense


# Task 6 – Check Budget
def check_budget(expenses_list, available_budget):
    """Compare total expenses with the available monthly budget."""

    total_expenses = calculate_total(expenses_list)

    # Determine the current budget status
    if available_budget > total_expenses:
        return "Within budget!"
    elif available_budget == total_expenses:
        return "Budget fully used!"
    else:
        return "Budget exceeded!"


# Task 7 – Count Expensive Transactions
def count_expensive_transactions(expenses_list, spending_limit):
    """Count expenses that exceed the specified spending limit."""

    counter = 0

    # Count every expense greater than the spending limit
    for expense in expenses_list:
        if expense > spending_limit:
            counter += 1

    return counter


# Bonus 1 – Calculate Budget Percentage
def calculate_budget_percentage(expenses_list, available_budget):
    """Calculate the percentage of the budget that has been used."""

    total_expenses = calculate_total(expenses_list)

    # Make sure the available budget is valid
    if available_budget <= 0:
        return "Please enter a valid budget!"

    return (total_expenses / available_budget) * 100


# Bonus 2 – Classify Expenses
def classify_expense(expense):
    """Classify an expense based on its amount."""

    if expense >= 300:
        return "High"
    elif expense >= 150:
        return "Medium"
    else:
        return "Low"


# Bonus 4 – Display Expense Summary
def display_summary(expenses_list, available_budget):
    """Generate and return a summary of all expenses and budget information."""

    # Reuse existing functions instead of repeating their logic
    total_expenses = calculate_total(expenses_list)
    average_expense = calculate_average(expenses_list)
    highest_expense = find_highest_expense(expenses_list)
    lowest_expense = find_lowest_expense(expenses_list)
    budget_status = check_budget(expenses_list, available_budget)

    # Calculate the remaining budget without displaying a negative amount
    if available_budget >= total_expenses:
        remaining_budget = available_budget - total_expenses
    else:
        remaining_budget = 0

    # Return all financial information in one formatted string
    return f"""
    ========== EXPENSE SUMMARY ==========

    Total Expenses:       {total_expenses} EGP
    Average Expense:      {average_expense:.2f} EGP
    Highest Expense:      {highest_expense} EGP
    Lowest Expense:       {lowest_expense} EGP

    Monthly Budget:       {available_budget} EGP
    Remaining Budget:     {remaining_budget} EGP
    Budget Status:        {budget_status}

    ====================================
    """


# ==========================================
# TESTING THE FUNCTIONS
# ==========================================

print("\n********** FUNCTION TESTING **********")

# Test Task 1 – Display the initial expenses
display_expenses(expenses)

# Test Task 2 – Add two new expenses
add_expense(expenses, 250)
add_expense(expenses, 100)

# Test Task 3 – Calculate total expenses
print(f"\nTotal Expenses: {calculate_total(expenses)} EGP")

# Test Task 4 – Calculate average expenses
print(f"Average Expense: {calculate_average(expenses):.2f} EGP")

# Test Task 5 – Find the highest and lowest expenses
print(f"Highest Expense: {find_highest_expense(expenses)} EGP")
print(f"Lowest Expense: {find_lowest_expense(expenses)} EGP")

# Test Task 6 – Check the available budget
print(f"Budget Status: {check_budget(expenses, monthly_budget)}")

# Test Task 7 – Count expenses above a specified limit
spending_limit = 100

print(
    f"Expenses above {spending_limit} EGP: "
    f"{count_expensive_transactions(expenses, spending_limit)}"
)

# Test Bonus 1 – Calculate the percentage of the budget used
budget_percentage = calculate_budget_percentage(expenses, monthly_budget)

print(f"Budget Used: {budget_percentage:.2f}%")

# Test Bonus 2 – Classify expenses with different amounts
print("\n========== EXPENSE CLASSIFICATION ==========")

print(f"350 EGP: {classify_expense(350)}")
print(f"200 EGP: {classify_expense(200)}")
print(f"75 EGP:  {classify_expense(75)}")


# ==========================================
# BONUS 3 – INTERACTIVE EXPENSE TRACKER
# ==========================================

print("\n********** PERSONAL EXPENSE TRACKER **********")

while True:
    # Display the available application options
    print("""
    ==================================
          PERSONAL EXPENSE TRACKER
    ==================================

    1. Display all expenses
    2. Add a new expense
    3. Display total expenses
    4. Check your budget
    5. Exit the application

    ==================================
    """)

    # Get the user's menu selection
    user_choice = input("Please select an option (1-5): ").strip()

    # Validate the user's selection
    while user_choice not in ["1", "2", "3", "4", "5"]:
        print("\n[!] Invalid selection! Please choose a number between 1 and 5.")
        user_choice = input("Your choice: ").strip()

    # Option 1 – Display all expenses
    if user_choice == "1":
        display_expenses(expenses)

    # Option 2 – Add a new expense
    elif user_choice == "2":
        entered_amount = input("\nEnter the expense amount (whole EGP): ").strip()

        # Accept only positive whole numbers
        while not entered_amount.isdigit() or int(entered_amount) <= 0:
            print("[!] Invalid amount! Please enter a positive whole number.")
            entered_amount = input("Enter the expense amount: ").strip()

        entered_amount = int(entered_amount)

        # Add the validated amount to the expenses list
        add_expense(expenses, entered_amount)

    # Option 3 – Display total expenses
    elif user_choice == "3":
        print(f"\nYour total expenses: {calculate_total(expenses)} EGP")

    # Option 4 – Check the current budget status
    elif user_choice == "4":
        print(f"\n{check_budget(expenses, monthly_budget)}")

    # Option 5 – Exit the application
    elif user_choice == "5":
        print("\nThank you for using Personal Expense Tracker!")
        print("Goodbye!")
        break


# ==========================================
# DISPLAY FINAL EXPENSE SUMMARY
# ==========================================

# Display the final summary after the user exits the application
print(display_summary(expenses, monthly_budget))
