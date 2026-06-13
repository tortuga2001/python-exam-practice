# Topic: Username validation
# Source: TUTORIAL3.py, lines 40-60
# Purpose: Validating input with len(), find(), isdigit(), if/elif/else, and function return values.
# Note: Original code/comments preserved. Only this header was added.

""" EX1: USER INPUT VALIDATION;
1. USERNAME NO MORE THAN 12 CHARACTERS
2. USERNAME MUST NOT CONTAIN ANY SPACES
3. USERNAME MUST NOT CONTAIN ANY DIGITS"""

def validate_username(username):
    if username.find(" ") != -1:
        return False
    elif username.isdigit():
        return False
    elif len(username) > 12:
        return False
    else:
        return True

# Example usage (add this to test the function)
username = input("Enter username:")
if validate_username(username):
    print("Valid username")
else:
    print("Invalid username")
