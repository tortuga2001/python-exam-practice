# Topic: Function basics and return values
# Source: TUTORIAL4.py, lines 1-55
# Purpose: Defining/calling functions, parameters, arguments, invoice display, arithmetic return values, and name formatting.
# Note: Original code/comments preserved. Only this header was added.

# Functions -->  A block of reusable code

def happy_birthday(name, age): # matching set of parameters (The position does matter!)
    print("Happy Birthday To YOU!")
    print(f"You are {age} years old, {name}!")
    print()

# invoking the function 3 times
happy_birthday("Alice", 25) # the data is called the argument (the position does matter!)
happy_birthday("Bob", 30)
happy_birthday("Charlie", 35)

# Invoice function
def display_invoice(username, amount, due_date):
    print(f"Hello {username}")
    print(f"Your bill of ${amount:.2f} is due: {due_date}")

display_invoice("Alice", 100.50, "2024-07-01")

# return --> used to end a function and send a result back to the caller

def add(x, y):
    z = x + y
    return z

def subtract(x, y):
    z = x - y
    return z


def multiply(x, y):
    z = x * y
    return z


def divide(x, y):
    z = x / y
    return z

print(add(1, 2))
print(subtract(5, 3))
print(multiply(4, 6))
print(divide(10, 2))

# CREATE NAME

def create_name(first_name, last_name):
    first_name = first_name.capitalize()
    last_name = last_name.capitalize()
    return first_name + " " + last_name

full_name = create_name("john", "doe")

print(full_name)
