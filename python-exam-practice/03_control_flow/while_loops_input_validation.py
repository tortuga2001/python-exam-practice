# Topic: While loops and input validation
# Source: TUTORIAL3.py, lines 88-114
# Purpose: Repeating prompts until valid input is entered.
# Note: Original code/comments preserved. Only this header was added.

# while loop --> executes a block of code as long as a specified condition is true

name =  input("Enter your name, please!")

while name == "":
    print("You did not enter your name!")
    """The next line is giving the user a chance to scape the loop, if not the loop will continue indefinitely"""
    name =  input("Enter your name, please!")

print(f"Hello, there! {name}")


food = input("What's your favorite food?")

while not food == "Q":
    print(f"Ah! {food} is delicious!")
    food = input("What's your favorite food? (Enter 'Q' to quit)")

print("Bbye!")

num =  int(input("Enter number between 1 and 10"))

while not 1 < num < 10:
    print(f"{num} is NOT valid number!")
    num =  int(input("Enter number between 1 and 10"))

print(f"{num} is a valid number!")
