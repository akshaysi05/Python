# Question 2: User Profile Builder (**kwargs)
# Write a function build_profile(**kwargs) that accepts any keyword arguments representing a user's details and returns a dictionary with:
# "profile" → the kwargs as-is
# "field_count" → number of fields provided
# "has_email" → True if email was passed, else False
# "summary" → a string: "Name: <name>, Age: <age>" — use "Unknown" if either is missing
# Example:

# result = build_profile(name="Alice", age=25, email="alice@example.com", city="NYC")

# # Expected output:
# {
#     "profile": {"name": "Alice", "age": 25, "email": "alice@example.com", "city": "NYC"},
#     "field_count": 4,
#     "has_email": True,
#     "summary": "Name: Alice, Age: 25"
# }

# Concepts tested: **kwargs, dictionary methods (.get()), f-strings, conditionals.

def build_profile(**kwargs):
    res={"profile":{},"field_count":0,"has_email":0,"summary":""}
   
    res["profile"]=kwargs
    res["field_count"]=len(kwargs)
    if "email" in kwargs:
        res["has_email"]=True
    else:
        res["has_email"]=False
    
    if "name" in kwargs:
        name = kwargs["name"]
    else:
        name = "Unknown"

    if "age" in kwargs:
        age = kwargs["age"]
    else:
        age = "Unknown"

    res["summary"] = f"Name: {name}, Age: {age}"
  
    return res





result = build_profile(name="Alice", age=25, email="alice@example.com", city="NYC")

print(result)