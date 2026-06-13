# Topic: Keyword arguments
# Source: TUTORIAL4.py, lines 90-118
# Purpose: Calling functions with keyword arguments, separators, string join(), and phone number formatting.
# Note: Original code/comments preserved. Only this header was added.

# KEYWORD ARGUMENTS --> preceeded by an identifier and the order doesn't matter

def hello(greeting, title, first, last):
    print(f"{greeting} {title} {first} {last}")

# positional arguments follow keyword arguments
hello(greeting="Hello", title="Dr.", first="Alice", last="Smith")


# get a list of numbers from the user and put dashes between them
# print("1", "2", "3", sep="-")

def user_numbers():
    numbers = input("Enter a seven-digit number: ").strip()

    if len(numbers) == 7 and numbers.isdigit():
        separated = "-".join(numbers)
        print(separated)
    else:
        print("Please enter exactly 7 digits.")

user_numbers()

# PHONE NUMBER FUNCTION

def get_phone(country,  area, first, last):
    print(f"({country}) [{area}] {first} - {last}")

print(get_phone(country="01", area="115", first="846",  last="421"))
