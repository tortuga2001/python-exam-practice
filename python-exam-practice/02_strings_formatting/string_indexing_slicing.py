# Topic: String indexing and slicing
# Source: TUTORIAL3.py, lines 64-70
# Purpose: String slicing with start/stop/step, negative indexing, and reverse slicing.
# Note: Original code/comments preserved. Only this header was added.

# INDEXING --> access elements in a string using their position [start : step : stop]

credit_number =  input("Enter your credit card number, please!")
print(credit_number[:4]) #starting index is inclusive, and the ending index is exclusive
print(credit_number[5:]) # python assumes the ending index is the end of the string
print(credit_number[-5::2]) # negative indexing starts from the end of the string, and the step of 2 means it will skip every other character
print(credit_number[::-1]) # reverses the string
