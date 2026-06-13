# Topic: Exception handling
# Source: TUTORIAL4.py, lines 704-723
# Purpose: try, except ZeroDivisionError, except ValueError, generic except, and finally.
# Note: Original code/comments preserved. Only this header was added.

# EXCEPTION HANDLING --> (ZeroDivisionError, ValueError, TypeError, IndexError, KeyError, FileNotFoundError, etc.)
# intrupts the normal flow of a program

try:
    number =  int(input("Enter a number: "))
    print(1 / number) # if the user enters 0 or a non-numeric value, this will raise an exception

except ZeroDivisionError:
    print("You cannot divide by ZERO!")

except ValueError:
    print("Enter an actual NUMBER, not a string!")

except Exception:
    print("Something went wrong!")

finally:
    # this block will always execute, regardless of whether an exception was raised or not
    # you can use this block to perform cleanup actions, such as closing files or releasing resources
    print("This will always execute, no matter what!")
