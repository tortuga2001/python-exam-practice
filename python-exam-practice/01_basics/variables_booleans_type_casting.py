# Topic: Variables, booleans, f-strings, type casting
# Source: TUTORIAL1.py, lines 1-18
# Purpose: Basic syntax for variables, boolean values, f-strings, input(), float(), and area calculation.
# Note: Original code/comments preserved. Only this header was added.

# VARIABLES
# f-strin: {variable(place_holder --> {})} --> embeding variables in strings

# A BOOLEAN is either True/False

is_student = True
print(f" Are you a student?{is_student}")

# Type-casting: converting a variable from one data type to another --> int(), float(), str(), bool()

# EX1: Rectangle Area Calculator
length =  float(input("Enter the length:"))
width = float(input("Enter the width:"))
area = length * width

# superscript: ² --> cm² --> on the Numpad: Alt + 0178
print(f" The area of the rectangle is {area}cm²")
