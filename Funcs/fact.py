# Question 6: Recursion — Factorial (Easy)
# Write a recursive function factorial(n) that returns the factorial of a non-negative integer n.
# Example:

# print(factorial(0))  # 1
# print(factorial(1))  # 1
# print(factorial(5))  # 120
# print(factorial(6))  # 720

# Constraints:
# Must use recursion — no loops allowed
# Handle the base case: factorial(0) returns 1
# Assume n is always a non-negative integer
# Concepts tested: recursion, base case, recursive case, function calling itself.


def factorial(n):

    if n == 0:
        return 1

    return n * factorial(n - 1)
print(factorial(0))
print(factorial(1))
print(factorial(5))
print(factorial(6))