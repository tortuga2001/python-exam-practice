# Topic: Input/output intro
# Source: TUTORIAL1.py, lines 11-18
# Purpose: Simple input, type conversion, calculation, and formatted output.
# Note: Original code/comments preserved. Only this header was added.

# EX1: Rectangle Area Calculator
length =  float(input("Enter the length:"))
width = float(input("Enter the width:"))
area = length * width

# superscript: ² --> cm² --> on the Numpad: Alt + 0178
print(f" The area of the rectangle is {area}cm²")
