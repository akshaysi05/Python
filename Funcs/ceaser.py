# Question 4: Caesar Cipher
# Write a function caesar_cipher(text, shift) that encrypts a string using a Caesar cipher and returns a dictionary with:
# "encrypted" → the encrypted string
# "decrypted" → the decrypted string (reverse the shift)
# "shift_used" → the shift value used
# Example:
# result = caesar_cipher("Hello, World!", 3)

# # Expected output:
# {
#     "encrypted": "Khoor, Zruog!",
#     "decrypted": "Hello, World!",
#     "shift_used": 3
# }

# Constraints:
# Only shift alphabetic characters; leave spaces and punctuation unchanged
# Preserve case (H → K, h → k)
# Handle wrap-around (Z shifted by 3 → C)
# Concepts tested: ord() and chr(), modulo for wrap-around, string iteration, conditionals


# --------------------------------------------------------------------------------------------------------------------------
