# Question 5: Run-Length Encoder
# Write a function run_length_encode(s) that takes a string and returns a dictionary with:
# "encoded" → the run-length encoded string (e.g., "aaabb" → "3a2b")
# "original_length" → length of the original string
# "encoded_length" → length of the encoded string
# "compression_ratio" → encoded_length / original_length, rounded to 2 decimal places
# Example:

# result = run_length_encode("aaabbccddddee")

# # Expected output:
# {
#     "encoded": "3a2b2c4d2e",
#     "original_length": 13,
#     "encoded_length": 10,
#     "compression_ratio": 0.77
# }

# Constraints:
# Assume the input string contains only lowercase letters
# If a character appears once, still include the count (e.g., "abc" → "1a1b1c")
# Concepts tested: string iteration, counters, string concatenation, loop logic with index tracking

def run_length_encode(s):
    encoded=""
    count=1

    res={"encoded":"","original_length":0,"encoded_length":0,"compression_ratio":0}
    
   
    for i in range(len(s)):
        if i < len(s) - 1 and s[i] == s[i + 1]:
            count += 1
        else:
            # Add count and character to the encoded string
            encoded += str(count) + s[i]
            count = 1
    res["encoded"]=encoded
    res["original_length"]=len(s)
    res["encoded_length"]=len(encoded)
    res["compression_ratio"]=round(len(encoded)/len(s),2)
    return res




result = run_length_encode("aaabbccddddee")
print(result)