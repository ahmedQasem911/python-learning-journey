from order_tools.orders import calculate_total
from order_tools.receipts import format_receipt

quantity = 2
item_name = "Pizza Chicken Ranch"
unit_price = 150

total = calculate_total(quantity, unit_price)
message = format_receipt(item_name, quantity, total)

print(message)
