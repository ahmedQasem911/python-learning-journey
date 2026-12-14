# Star Wars Data Explorer
# -----------------------
# A simple program that asks for a Star Wars data category, fetches it from
# the SWAPI (Mimo) API, and prints the name of each item.
#
# How it works:
#     1. Asks the user for a category, then removes extra spaces and converts
#        it to lowercase (tested with "people").
#     2. Builds the API URL from the category and sends a GET request.
#     3. Checks the response with raise_for_status() and converts the JSON
#        body into Python data, or returns None if there is an HTTP error.
#     4. Prints the name of each item, or "Unable to download data" if no
#        data was returned.
#
# Concepts practiced:
#     - Working with APIs using the requests library
#     - GET requests and HTTP status checking
#     - Parsing JSON data
#     - Lists of dictionaries
#     - Error handling with try / except (requests.HTTPError)
#     - Functions with parameters and return values
#     - User input with input()
#     - String methods (strip, lower)
#     - Loops and conditional logic (for, if / else)
#     - String formatting with f-strings

import requests


def fetch_data(option):
    url = f"https://swapi.mimo.dev/api/{option}/"
    data = []

    try:
        response = requests.get(url)
        response.raise_for_status()

        data = response.json()

        return data
    except requests.HTTPError:
        return None


option = input("What Star Wars data you would like to explore? ").strip().lower()

data = fetch_data(option)

if data:
    for item in data:
        print(item["name"])
else:
    print("Unable to download data")
