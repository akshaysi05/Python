# Question 3: Shopping Cart
# Write a function cart_summary(items) that takes a list of tuples where each tuple is (item_name, price, quantity) and returns a dictionary with:
# "total" → total cost across all items, rounded to 2 decimal places
# "most_expensive" → name of the item with the highest unit price
# "item_totals" → a dictionary mapping each item name to its subtotal (price × quantity)
# Example:

# items = [("apple", 0.5, 10), ("milk", 1.2, 3), ("bread", 2.5, 2)]

# result = cart_summary(items)

# # Expected output:
# {
#     "total": 14.6,
#     "most_expensive": "bread",
#     "item_totals": {
#         "apple": 5.0,
#         "milk": 3.6,
#         "bread": 5.0
#     }
# }

# Constraints:
# Do not use any external libraries
# Assume item names are unique



def cart_summary(items):
    dsc = {
        "total": 0,
        "most_expensive": "",
        "item_totals": {}
    }

    max_price = 0

    for item, price, quantity in items:
        subtotal = price * quantity

        # Add item subtotal
        dsc["item_totals"][item] = subtotal

        # Add to total
        dsc["total"] += subtotal

        # Check most expensive item
        if price > max_price:
            max_price = price
            dsc["most_expensive"] = item

    
    dsc["total"] = round(dsc["total"], 2)

    return dsc


items = [
    ("apple", 0.5, 10),
    ("milk", 1.2, 3),
    ("bread", 2.5, 2)
]

result = cart_summary(items)

print(result)