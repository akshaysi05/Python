# Question 2: Number Categorizer
# Write a function categorize_numbers(numbers) that takes a list of integers and returns a dictionary with:
# "even" → list of even numbers
# "odd" → list of odd numbers
# "prime" → list of prime numbers
# "sum_of_primes" → sum of all prime numbers in the list
# Example:

# numbers = [2, 3, 4, 5, 6, 7, 8, 9, 10, 11]

# result = categorize_numbers(numbers)

# # Expected output:
# {
#     "even": [2, 4, 6, 8, 10],
#     "odd": [3, 5, 7, 9, 11],
#     "prime": [2, 3, 5, 7, 11],
#     "sum_of_primes": 28
# }

# Constraints:
# Write a helper function is_prime(n) — do not hardcode prime checks
# A number can appear in multiple categories (e.g., 2 is both even and prime


def is_prime(n):
    if n <= 1:
        return False

    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False

    return True


def categorize_numbers(numbers):
    dsc = {
        "even": [],
        "odd": [],
        "prime": [],
        "sum_of_primes": 0
    }

    for num in numbers:

        if is_prime(num):
          
          dsc["prime"].append(num)
          dsc["sum_of_primes"] += num
        if num%2==0:
            dsc["even"].append(num)
        else:
             dsc["odd"].append(num)
        

        
    

    return dsc


numbers = [2, 3, 4, 5, 6, 7, 8, 9, 10, 11]

result = categorize_numbers(numbers)

print(result)
