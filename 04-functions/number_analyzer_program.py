# Number Analyzer Program
# -----------------------
# A simple program that analyzes a number and reports its basic properties.
#
# How it works:
#     1. Checks whether the number is odd or even.
#     2. Finds all the factors of the number.
#     3. Uses the factors to check whether the number is prime.
#     4. Prints the result of each step.
#
# Concepts practiced:
#     - Functions with parameters and return values
#     - Conditional logic (if / else)
#     - While loops
#     - Modulo operator (%)
#     - Lists and the append method
#     - String formatting with f-strings

LINE_WIDTH = 50

print("=" * LINE_WIDTH)
print("Number Analyzer Program".center(LINE_WIDTH))
print("=" * LINE_WIDTH)


def check_odd_even(number):
    if number % 2 == 0:
        print(f"{number} is an even number")
    else:
        print(f"{number} is an odd number")


def get_factors(number):
    factors = []
    iteration_index = 1
    while iteration_index <= number:
        if number % iteration_index == 0:
            factors.append(iteration_index)
        iteration_index += 1
    print(f"The factors of {number} are: {factors}")
    return factors


def check_prime(number, factors):
    if len(factors) == 2:
        print(f"{number} is a prime number")
    else:
        print(f"{number} is not a prime number")


def analyze_number(number):
    check_odd_even(number)
    factors = get_factors(number)
    check_prime(number, factors)


user_input = input("Enter a positive whole number: ")

while not user_input.isdigit() or int(user_input) == 0:
    print("Invalid input! Please enter a positive whole number.")
    user_input = input("Enter a positive whole number: ")

analyze_number(int(user_input))
