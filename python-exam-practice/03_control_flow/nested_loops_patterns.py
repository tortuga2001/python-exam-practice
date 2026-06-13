# Topic: Nested loops
# Source: TUTORIAL3.py, lines 213-232
# Purpose: Outer/inner loops for printing rows and columns with a chosen symbol.
# Note: Original code/comments preserved. Only this header was added.

# NESTED LOOPS --> a loop inside another loop
                    #OUTER LOOP:
                        #INNER LOOP:

# Ask the user for the pattern size and symbol
rows = int(input("Enter the number of rows: "))
columns = int(input("Enter the number of columns: "))
symbol = input("Enter a symbol to use: ")

if rows <= 0 or columns <= 0:
    print("Rows and columns must be greater than 0.")
elif symbol == "":
    print("Please enter a symbol.")
else:
    # Print the pattern
    """ for Running certain lines, select and press SHIFT + ENTER"""
    for i in range(rows):
        for j in range(columns):
            print(symbol, end=" ")
        print()  # Print a newline after each row
