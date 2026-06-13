# Topic: For loops, range(), continue
# Source: TUTORIAL3.py, lines 147-166
# Purpose: range(start, stop, step), continue, and loop printing behavior.
# Note: Original code/comments preserved. Only this header was added.

# for loop --> iterates over a sequence (like a list, tuple, string) or other iterable objects

for x in range(1, 11, 2): # range(start, stop, step) --> stop point is excluded
    print(x)

# you can itterate over a string using a for loop

card_number =  "1234-5678-9012-3456"

# end="" means that the next print statement will be on the same line, instead of a new line

for r in range(1, 100):
    if r == 13:
        print("Unlucky number!")
        """break # breaks out of the loop entirely when the condition is met"""
        continue # skips the rest of the code in the loop when the condition is met and moves to the next iteration
    else:
        print(r, end=" ")

""" NOTE: While loop tend to function better when you want to run a prompt infinitely like when you are asking for user input."""
