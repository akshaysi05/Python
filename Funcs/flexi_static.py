# Question 1: Flexible Statistics (*args)
# Write a function calculate_stats(*args) that accepts any number of integers and returns a dictionary with:
# "count" → total numbers passed
# "sum" → total sum
# "average" → mean, rounded to 2 decimal places
# "min" → smallest value
# "max" → largest value
# Example:

# result = calculate_stats(10, 20, 30, 40, 50)

# # Expected output:
# {
#     "count": 5,
#     "sum": 150,
#     "average": 30.0,
#     "min": 10,
#     "max": 50
# }

# Constraints:
# Must use *args — do not accept a list as input
# Handle at least 1 argument
# Concepts tested: *args, built-in functions, dictionary construction.

def Flexible_Statistics(*args):
    res={"count":0,"sum":0,"average":0,"min":0,"max":0}
    count=0
    add=0
    count=len(args)
    add=sum(args)
    res["count"]=count
    res["sum"]=add
    res["average"]=add/count
    res["min"]=min(args)
    res["max"]=max(args)


    return res


result = Flexible_Statistics(10, 20, 30, 40, 50)
print(result)