# Topic: Substitution cipher
# Source: TUTORIAL4.py, lines 517-570
# Purpose: random.shuffle(), string module, encryption/decryption functions, indexing, and __main__ guard.
# Note: Original code/comments preserved. Only this header was added.

# EX --> SUBSTITUTION CIPHER ENCRYPTION PROGRAM

import random
import string

def main():
    chars = " " + string.punctuation + string.digits + string.ascii_letters
    chars = list(chars)
    #random.shuffle(chars) --> shuffles the list in place and returns None
    # create a copy of the original list of characters before shuffling it, so we can use it for decryption later.
    key = chars.copy()

    random.shuffle(key)
    print(f"key: {key}")
    print(f"chars: {chars}")

    encrypted = encrypt(chars, key)
    decrypted = decrypt(chars, key)

    print(f"Encrypted message: {encrypted}")
    print(f"Decrypted message: {decrypted}")


# Encrypt
def encrypt(chars, key):

    plain_text = input("Enter the text to encrypt: ")
    cipher_text = ""

    for letter in plain_text:
        index =  chars.index(letter)
        cipher_text += key[index]

    print(f"original message: {plain_text}")
    print(f"encrypted message: {cipher_text}")
    return cipher_text

# Decrypt
def decrypt(chars, key):
    cipher_text = input("Enter the text to decrypt: ")
    plain_text = ""

    for letter in cipher_text:
        index =  key.index(letter)
        plain_text += chars[index]

    print(f"original message: {plain_text}")
    print(f"encrypted message: {cipher_text}")
    return plain_text



if __name__ == "__main__":
    main()
