# Question 1: Palindrome Filter
# Write a function filter_palindromes(words) that takes a list of strings and returns a dictionary with:
# "palindromes" → list of words that are palindromes
# "non_palindromes" → list of words that are not
# "longest_palindrome" → the longest palindrome found (None if none exist)
# Example:

# words = ["racecar", "hello", "level", "world", "madam", "python"]

# result = filter_palindromes(words)

# # Expected output:
# {
#     "palindromes": ["racecar", "level", "madam"],
#     "non_palindromes": ["hello", "world", "python"],
#     "longest_palindrome": "racecar"
# }

# Constraints:
# Case-insensitive comparison ("Racecar" counts as a palindrome)
# Preserve original order in both lists



def filter_palindromes(words):
    dsc={"palindromes":[],"non_palindromes":[],"longest_palindrome":""}
    # palindromes = []
    # non_palindromes = []
    for palin in words:
        if palin.lower() == palin.lower()[::-1]:
            dsc["palindromes"].append(palin)
        else:
            dsc["non_palindromes"].append(palin)

    if dsc["palindromes"]:
        dsc["longest_palindrome"]=max(dsc["palindromes"])
    return dsc

    


words = ["racecar", "hello", "level", "world", "madam", "python"]

result = filter_palindromes(words)

print(result)

# def filter_palindromes(words):
#     palindromes = []
#     non_palindromes = []

#     for word in words:
#         # Case-insensitive palindrome check
#         if word.lower() == word.lower()[::-1]:
#             palindromes.append(word)
#         else:
#             non_palindromes.append(word)

#     # Find the longest palindrome
#     longest_palindrome = None
#     if palindromes:
#         longest_palindrome = max(palindromes, key=len)

#     return {
#         "palindromes": palindromes,
#         "non_palindromes": non_palindromes,
#         "longest_palindrome": longest_palindrome
#     }


# # Example usage
# words = ["racecar", "hello", "level", "world", "madam", "python"]

# result = filter_palindromes(words)
# print(result)


# def filter_palindromes(words):
#     dsc = {
#         "palindromes": [],
#         "non_palindromes": [],
#         "longest_palindrome": None
#     }

#     for palin in words:
#         if palin.lower() == palin.lower()[::-1]:
#             dsc["palindromes"].append(palin)
#         else:
#             dsc["non_palindromes"].append(palin)

#     if dsc["palindromes"]:
#         dsc["longest_palindrome"] = max(dsc["palindromes"], key=len)

#     return dsc


# words = ["racecar", "hello", "level", "world", "madam", "python"]

# result = filter_palindromes(words)
# print(result)