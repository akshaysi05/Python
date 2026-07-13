# Question 5: Combined *args and **kwargs — Order Summary
# Write a function order_summary(*items, **options) where:
# *items → product names being ordered
# **options → optional settings: discount (int, default 0), tax (float, default 0.0), label (str, default "Order")
# The function should return a dictionary with:
# "label" → the label from options
# "items" → list of items
# "item_count" → number of items
# "discount" → discount value used
# "tax" → tax value used
# Example:

# result = order_summary("apple", "milk", "bread", discount=10, tax=1.5, label="Weekly Shop")

# # Expected output:
# {
#     "label": "Weekly Shop",
#     "items": ["apple", "milk", "bread"],
#     "item_count": 3,
#     "discount": 10,
#     "tax": 1.5
# }

# Constraints:
# Must use both *args and **kwargs in the same function signature
# Use .get() with defaults for optional keys
# Concepts tested: combining *args and **kwargs, .get() with defaults, list conversion.


def order_summary(*items, **options):
    res = {
        "label": "",
        "items": [],
        "item_count": 0,
        "discount": 0,
        "tax": 0.0
    }
    res["label"]=options.get("label")
    res["items"]=list(items)
    res["item_count"]=len(items)
    res["discount"]=options.get("discount")
    res["tax"]=options.get("tax")


    return res


result = order_summary("apple", "milk", "bread", discount=10, tax=1.5, label="Weekly Shop")
print(result)