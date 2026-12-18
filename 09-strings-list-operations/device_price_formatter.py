# Device Price Formatter
# ----------------------
# A simple program that takes a single string of device data, cleans it up,
# and prints each device's name and price in a readable format.
#
# How it works:
#     1. Stores all the devices in one string, where devices are separated by
#        "|" and each name and price are separated by ",".
#     2. Splits the string into a list of devices, then loops through them.
#     3. Splits each device into its name and price, and converts the price
#        to an integer.
#     4. Builds a formatted string with the name right-aligned to 15
#        characters, then replaces the "@" characters with "a" to fix the
#        corrupted names.
#     5. Adds each formatted string to a new list, then prints every item.
#
# Concepts practiced:
#     - String splitting with split()
#     - Looping through lists with for
#     - List indexing
#     - Type conversion with int()
#     - Replacing text with replace()
#     - Appending to a list with append()
#     - String formatting with f-strings (alignment)
#     - Basic arithmetic

data = "14inch l@ptop,699|16inch l@ptop,999|sm@rtphone,1099|t@blet,499|g@ming pc,1999"

device_list = data.split("|")

formatted_list = []

for device in device_list:
    device_info_list = device.split(",")
    name = device_info_list[0]
    price = int(device_info_list[1])
    new_price = int(price + (price * 0.1))
    formatted_device = f"Device Name: {name:>15}, Device Price: ${price}"
    corrected_formatted_device = formatted_device.replace("@", "a")
    formatted_list.append(corrected_formatted_device)

for item in formatted_list:
    print(item)
