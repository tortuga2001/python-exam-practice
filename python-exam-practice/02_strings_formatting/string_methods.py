# Topic: String methods
# Source: TUTORIAL3.py, lines 1-39
# Purpose: len(), find(), rfind(), capitalize(), upper(), isdigit(), isalpha(), lower(), title(), strip(), replace(), count(), help(str).
# Note: Original code/comments preserved. Only this header was added.

# Method len() --> all characters including the whitespace are counted

name = input("Enter your FULL name, please!")
phone_number = input("Enter your phone number, please!")

result = len(name)

"""THE .find() method returns the first occurence of a specific character => the position"""
result = name.find(" ")

""" LAST OCCURENCE OF A CHARACTER IN A STRING => .rfind() method
If python is unable to find a character it will return [-1]"""
result = name.rfind("O")

"""Capitalizes the first letter of the string"""
result = name.capitalize() 

"""Converts all characters to uppercase"""
result = name.upper()  

result = name.isdigit()  # Checks if all characters in the string are digits (returns True or False)

result = name.isalpha()  # Checks if all characters in the string are alphabetic (returns True or False)

result = name.lower()  # Converts all characters to lowercase

result = name.title()  # Capitalizes the first letter of each word in the string

result = name.strip()  # Removes leading and trailing whitespace from the string

result = name.replace(" ", "_")  # Replaces all occurrences of a specified character(LEFTMOST) with another character(RIGHTMOST)

result = phone_number.count("-")  # Counts the number of occurrences of a specified character in the string

print(result)

# A comprehensive list of all string methods
print(help(str))
