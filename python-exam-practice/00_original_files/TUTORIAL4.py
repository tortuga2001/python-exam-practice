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

# default arguments --> positional/ default/ keyword/ arbitrary

# Non-default arguments must be defined before default arguments!!!
def net_price(list_price, discount=0, tax=0.05):
    return list_price * (1 - discount) * (1+ tax)
# if we pass another value for the discount, it will override the default value
print(net_price(100, 0.1, 0)) #??

# COUNT UP TIMER

import numbers
import string
import time

def count(end, start):
    for x in range(end, start -1, -1):
        print(x)
        time.sleep(1)
    print("Done!")

count(10, 0)

# AGAIN

import time 

def count(end, start=0):
    for x in range(start, end+1):
        print(x)
        time.sleep(1)
    print("Done!")

count(30, 15)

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

# ARBITRARY ARGUMENTS --> when we don't know how many arguments will be passed to the function
# *args --> non-keyworded variable length arguments (tuple)
# **kwargs --> keyworded variable length arguments (dictionary)
# * unpacks the arguments

def add(a, b):
    return a + b

# only takes 2 args
print(add(1, 2))

def add(*args):
    # print(type(args)) # tuple
    for arg in args:
        total += arg
    return total

print(add(1))

def display_name(*args):
    for arg in args:
        print(arg, end=" ")

display_name("spongebob","harold", "squarepants")

# **kwargs -->  multiple keyword arguments

def print_address(**kwargs):
    #print(type(kwargs)) # dict
    for value in kwargs.values():
        print(value, end=" ")
    for key in kwargs.keys():
        print(key, end=": ")

# just for readability reasons
print_address(street="via condove", 
              city="Torino", 
              state="Piemonte", 
              zip="10129")

def print_address(**kwargs):
    for key, value in kwargs.items(): # items() returns a list of tuples (key, value)
        print(f"{key}: {value}")
print_address(street="via condove", 
              city="Torino", 
              state="Piemonte", 
              zip="10129")

# Syntax for defining a function with **kwargs before *args 
# *args collects positional arguments
# **kwargs collects keyword arguments
# positional arguments must be defined before keyword arguments
def shipping_label(*args, **kwargs):
    for arg in args:
        print(arg, end=" ")
    print()
    """for value in kwargs.values():
        print(value, end=" ")"""
    
    if "apt" in kwargs:
        print(f"{kwargs.get('street')}, {kwargs.get('apt')}")
    elif "pobox" in kwargs:
        print(f"{kwargs.get('street')}")
        print(f"{kwargs.get('pobox')}") 
    else:
        print(f"{kwargs.get('city')}, {kwargs.get('state')} {kwargs.get('zip')}")

shipping_label("Alice", "Smith", 
               street="123 Main St", 
               apt="4B", 
               pobox = "PO Box 567",
               city="Anytown", 
               state="CA", 
               zip="12345")

# ITERABLES --> objects that can be looped over (lists, tuples, dictionaries, sets, strings)
#           --> can return its elements one at a time

numbers = [1, 2, 3, 4, 5]

for number in numbers:
    print(number)

for item in reversed(numbers):
    print(item)

# you can't reverse a set
fruits = {"apple", "banana", "cherry"}
for fruit in fruits:
    print(fruit)

name = "Ayla Da Yapper"
for char in name:
    print(char, end=" * -- *")

my_dictionary = {"A": 1, "B": 2, "C": 3}
for key in my_dictionary:
    print(key, end=" ")
for value in my_dictionary.values():
    print(value, end=" ")
# for both key and value --> items()
for key, value in my_dictionary.items():
    print(f"{key} = {value}")

# Membership operator --> in / not in
# value / variable can be found in the sequence or not (string, list, tuple, set, dictionary)

word = "banana"

letter = input("guess the letter in the secret word: ")

if letter in word:
    print(f"Yes, {letter} is in the word!")
else:
    print(f"No, {letter} is not in the word!")

# creat a set of students
students = {"Alice", "Bob", "Charlie"}

student =  input("Enter the name of the student: ")

if student in students:
    print(f"{student} is in the class!")
else:
    print(f"{student} is not in the class!")

# create a dictionary of student grades
grades = {"Alice": "A", "Bob": "B", "Charlie": "C"}

student = input("Enter the name of the student: ")

if student in grades:
    # indexing the dictionary will retrieve the value associated with the key (student)
    print(f"{student} got a grade of {grades[student]}")

else:
    print(f"{student} is not in the class!")


email =  "bawrawn8012@gmail.com"

if "@" in email and "." in email:
    print("Valid email address")
else:
    print("Invalid email address")


# NOTE: The membership operators will return a boolean wheather a value/ variable is in a sequence or not.


# List comprehension --> a concise way to create lists [expression for value in iterable if condition]

doubles =  []
for x in range(1, 11):
    doubles.append(x  * 2)
print(doubles)

# using list comprehension

doubles = [x * 2 for x in range(1, 11)]
print(doubles)

triples = [y * 3 for y in range(1, 11)]
print(triples)

squares = [z ** 2 for z in range(1, 11)]
print(squares)

# string comprehension

fruits = ["apple", "banana", "cherry"]
# Also you can replace our iterables of fruits with the list but it reduces  the readability of the code
fruits = [fruit.upper() for fruit in fruits]
print(fruits)

fruits_chars = [fruit[0] for fruit in fruits]
print(fruits_chars)

# Let's work with conditional list comprehension
numbers = [1, 2, -3, -4, -5, 6, 7, 8, 9, 10]

positive_nums = [num for num in numbers if num >= 0]
even_nums = [num for num in numbers if num % 2 == 0]
odd_nums =  [num for num in numbers if num % 2 != 0 or num % 2 == 1]
print(positive_nums)
print(even_nums)
print(odd_nums)

# passing grades
grades = [85, 92, 78, 90, 88, 95, 80, 55, 60, 45, 70, 82]
passing_grades =  [grade for grade in grades if grade >= 60 and grade <= 100]
print(passing_grades)

# Match-case statements --> Alternative to if-elif-else statements

def weekend_activity(day):
    match day:
        case "Saturday" | "Sunday":
            return "Relax and enjoy your weekend!"
        case "Friday":
            return "Get ready for the weekend!"
        case _:
            return "It's a weekday, time to work!"
        
# MODULES 

# print(help(math)) # built-in module that provides mathematical functions and constants
import math
#import math as m # aliasing
#from math import sqrt # importing specific function from a module

a, b, c, d, e = 1, 2, 3, 4, 5

print(math.e ** a)
print(math.e ** b)
print(math.e ** c)
print(math.e ** d)
print(math.e ** e)


# Let's creat a MODULE 
pass


# VARIABLE SCOPE --> the region of the program where a variable is defined and can be accessed
# SCOPE RESOLUT --> LEGB --> Local, Enclosing, Global, Built-in

def func1():
    a =  1
    print(a)

def func2():
    b =  2
    print(b) # can't access a because of variable scope, a is local to func1 and b is local to func2

func1()
func2()

# Double UNDERscore --> dunder --> __name__ == __main__

def main():
    print("This is the main function.")

if __name__ == '__main__':
    main()


# EX: Banking program

def show_balance(balance):
    print(f"Your balance is ${balance:.2f}")
def deposit():
    amount =  float(input("Enter the amount to deposit: "))
    if amount < 0:
        print("That's not a valid amount, please try again.")
        # we return 0 here because we don't want to change the balance if the user enters an invalid amount.
        return 0
    else:
        return amount
def withdraw(balance):
    amount =  float(input("Enter the amount to withdraw: "))
    if amount > balance:
        print("Insufficient funds, please try again.")
        return 0 
    elif amount < 0:
        print("amount must be greater than 0, please try again.")
        return 0
    else:
        return amount

def main():
    balance =  0
    is_running = True

    while is_running:
        print("**********************************")
        print("          Banking program         ")
        print("1.         Show Balance           ")
        print("2.           Deposit              ")
        print("3.          Withdraw              ")
        print("4.           Exit                 ")
        print("**********************************")

        choice = input("enter your choice (1-4): ")

        if choice == "1":
            show_balance(balance)
        elif choice == "2":
            balance += deposit()
        elif choice == "3":
            balance -=withdraw(balance)
        elif choice == "4":
            print("Thank you for using the banking program!")
            is_running = False
        else:
            print("Invalid choice, please try again.")

# the following means that this program can be imported as a module or run as a standalone program.
if __name__ == "__main__":
    main()


# Python Slot Machine
import random

def spin_row():
    # we generate a list because a list is ordered and we can access the elements by indexing
    symbols = ["🍒", "🍋", "🍊", "🍉", "💎"]

    """results = []
    for symbol in symbols:
        results.append(random.choice(symbols))
    return results"""

    # LIST COMPREHENSION
    # for every iteration(_) in range 3 return a random symbol from the previous list.
    return [random.choice(symbols) for _ in range(3)]

def print_row(row):
    # by the join method we take our iterable(in case a list) and we concatenate each element with a spcae.
    print(" | ".join(row))

def get_payout(row, bet):
    if row[0] == row[1] == row[2]:
        if row[0] == '💎':
            return bet * 10
        elif row[0] == '🍉':
            return bet * 5
        elif row[0] == '🍊':
            return bet * 2
        elif row[0] == '🍋':
            return bet * 1
        elif row[0] == '🍒':
            return bet * 1
    return 0

def main():
    balance = 100
    print("Welcome to the Python Slot Machine!")
    # widow shortcut for emoji --> win + semicolon
    print("Symbols: 🍒 🍋 🍊 🍉 💎")    

    while balance > 0:
        print(f"Current balance: ${balance:.2f}")

        bet =  input("Enter your bet amount: ")
        # we can not use isdigit() while typecasting the user input to float or int 'cause it only works with strings.
        if not bet.isdigit():
            print("Invalid bet amount, please enter a number.")
            # continue will skip the current iteration of this loop and start from the beginning.
            continue
        
        bet = int(bet)
        
        if bet > balance:
            print("Insufficient funds DUDE!")
            # continue --> Skip the rest of this loop iteration and start the next one.
            continue

        if bet <= 0:
           print("bet must be greater equal to zero!")
           continue 

        balance -= bet

        row = spin_row()
        #print(row)
        print("Spinning...\n")
        # we pass in the row arg that is returned to us after we spin the row.
        print_row(row)

        payout = get_payout(row, bet)

        if payout > 0:
            print(f"You WON! You got a payout of ${payout:.2f}!")
        else:
            print("Sorry, you lost this round.")

        balance += payout

        play_again = input("Do you want to play again? (y/n): ")

        if play_again.lower() != "y":
            print("Thanks for playing! Goodbye!")
            break
        else:
            print("\nStarting a new round...\n")
    print("************************************************")
    print(f"Game over! Your final balance is ${balance:.2f}.")
    print("************************************************")

if __name__ == "__main__":
    main()

# NOTE:  continue --> stop the current loop and start the next
#        return -->  exits the current function and returns a value (if any) to the caller.

# EX --> SUBSTITUTION CIPHER ENCRYPTION PROGRAM

import random
import string

def main():
    chars = " " + string.punctuation + string.digits + string.ascii_letters
    chars = list(chars)
    #random.shuffle(chars) --> shuffles the list in place and returns None
    # create a copy of the original list of characters before shuffling it, so we can use it for decryption later.
    key = chars.copy()

    random.shuffle(key)
    print(f"key: {key}")
    print(f"chars: {chars}")

    encrypted = encrypt(chars, key)
    decrypted = decrypt(chars, key)

    print(f"Encrypted message: {encrypted}")
    print(f"Decrypted message: {decrypted}")


# Encrypt
def encrypt(chars, key):

    plain_text = input("Enter the text to encrypt: ")
    cipher_text = ""

    for letter in plain_text:
        index =  chars.index(letter)
        cipher_text += key[index]

    print(f"original message: {plain_text}")
    print(f"encrypted message: {cipher_text}")
    return cipher_text

# Decrypt
def decrypt(chars, key):
    cipher_text = input("Enter the text to decrypt: ")
    plain_text = ""

    for letter in cipher_text:
        index =  key.index(letter)
        plain_text += chars[index]

    print(f"original message: {plain_text}")
    print(f"encrypted message: {cipher_text}")
    return plain_text



if __name__ == "__main__":
    main()

# Hangmaan Game

from wordslist4 import words
import random

# words = ("python", "programming", "hangman", "challenge", "developer", "function", "variable", "iteration", "condition", "syntax")


hangman_art = {
    0: [
        "**********",
        "",
        "",
        "",
        "",
        "**********"
    ],
    1: [
        "**********",
        "",
        " O",
        "",
        "",
        "**********"
    ],
    2: [
        "**********",
        "",
        " O",
        " |",
        "",
        "**********"
    ],
    3: [
        "**********",
        "",
        " O",
        "/|",
        "",
        "**********"
    ],
    4: [
        "**********",
        "",
        " O",
        "/|\\",
        "",
        "**********"
    ],
    5: [
        "**********",
        "",
        " O",
        "/|\\",
        "/",
        "**********"
    ],
    6: [
        "**********",
        "",
        " O",
        "/|\\",
        "/ \\",
        "**********"
    ]
}


def display_hangman(wrong_guesses):
    for line in hangman_art[wrong_guesses]:
        print(line)

def display_hint(hint):
    # show the current hint to the player
    print(" ".join(hint))

def display_answer(answer):
    print(" ".join(answer))    

def main():
    answer =  random.choice(words)
    # print(answer)

    hint = ["_"] *len(answer)
    # print(hint)

    wrong_guesses = 0
    # set to store guessed letters
    guessed_letters = set()
    is_running = True


    while is_running:
        display_hangman(wrong_guesses)
        display_hint(hint)
        # display_answer(answer)
        guess = input("Guess a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter.")
            continue
        if guess in guessed_letters:
            print(f"{guess} is already guessed. Try another letter.")
            # continue --> to skip the current loop iteration
            continue
        # the .add() method adds an element to a set if the elemet is present it remains unchanged.
        guessed_letters.add(guess)
        

        if guess in answer:
            for i in range(len(answer)):
                if answer[i] == guess:
                    hint[i] = guess
        
        else:
            wrong_guesses += 1

        if "_" not in hint:
            display_hangman(wrong_guesses)
            display_answer(answer)
            print("Congratulations! You guessed the word!")
            is_running = False

        elif wrong_guesses >= len(hangman_art) - 1:
            display_hangman(wrong_guesses)
            display_answer(answer)
            print("Sorry, you ran out of guesses. The word was:", answer)
            is_running = False

if __name__ == "__main__":
    main()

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

# Python file detection

# os --> operating system module
import os

file_path = "tester.txt"
# file_path2 = "stuff/tester.txt"

# return a boolean indicating whether the file exists or not
if os.path.exists(file_path):
    print(f"{file_path} exists!")
else:
    print(f"{file_path} does not exist!")

"""if os.path.exists(file_path2):
    print(f"{file_path2} exists!")
else:
    print(f"{file_path2} does not exist!")"""

import os

# "meow.txt"
file_path =  r"C:\Users\Azarnasr\OneDrive\Desktop\2nd Semester\MOCK-Git\stuff\meow.txt"
# file_path = "C:/Users/Azarnasr/OneDrive/Desktop/2nd Semester/MOCK-Git/stuff/meow.txt" 
# you can use either forward slashes or double back slashes or r before the string to indicate a raw string, which treats backslashes as literal characters and prevents them from being interpreted as escape characters.

if os.path.exists(file_path):
    print(f"{file_path} exists!")


else:
    print("The location does not exist!")


# EX

import os

# "meow.txt"
file_path =  r"C:\Users\Azarnasr\OneDrive\Desktop\2nd Semester\MOCK-Git\stuff\meow.txt"
# file_path = "C:/Users/Azarnasr/OneDrive/Desktop/2nd Semester/MOCK-Git/stuff/meow.txt" 
# you can use either forward slashes or double back slashes or r before the string to indicate a raw string, which treats backslashes as literal characters and prevents them from being interpreted as escape characters.

if os.path.exists(file_path):
    print(f"{file_path} exists!")

    if os.path.isfile(file_path):
        print(f"{file_path} is a file.")
    elif os.path.isdir(file_path):
        print(f"{file_path} is a directory.") # Change the current path before testing this case

else:
    print("The location does not exist!")


# Writing output files (.txt, .csv, .json, .xml, etc.)

# Plain text files (.txt)
txt_data = "I like burrata!"

# relative vs absolute file paths --> Relative path = “start from where I am now”
#                                     Absolute path = “go to this exact location”
#                                     "tester.txt" is relative
#                                     "stuff/tester.txt" is relative
#                                     "C:\\...\\stuff\\tester.txt" is absolute


# file_path = "output.txt" # relative path
file_path = r"C:\Users\Azarnasr\OneDrive\Desktop\2nd Semester\BRO_CODE\output.txt" # absolute path

# create a file
# "x" mode = create a new file, if the file already exists, it will raise an error
# "w" mode = create a new file, if the file already exists, it will overwrite the existing file
# "a" mode = create a new file, if the file already exists, it will append to the existing file
# "r" mode = read the file, if the file does not exist, it will raise an error

try:
    with open(file=file_path, mode="a") as file:
        file.write(txt_data)
        print(f"text file {file_path} has been created.")

except FileExistsError:
    print(f"{file_path} already exists")

# Writing output files (.txt, .csv, .json, .xml, etc.)

# Plain text files (.txt)
txt_data = "I like burrata!"

# relative vs absolute file paths --> Relative path = “start from where I am now”
#                                     Absolute path = “go to this exact location”
#                                     "tester.txt" is relative
#                                     "stuff/tester.txt" is relative
#                                     "C:\\...\\stuff\\tester.txt" is absolute


# file_path = "output.txt" # relative path
file_path = r"C:\Users\Azarnasr\OneDrive\Desktop\2nd Semester\BRO_CODE\output.txt" # absolute path

# create a file
# "x" mode = create a new file, if the file already exists, it will raise an error
# "w" mode = create a new file, if the file already exists, it will overwrite the existing file
# "a" mode = create a new file, if the file already exists, it will append to the existing file
# "r" mode = read the file, if the file does not exist, it will raise an error

try:
    with open(file=file_path, mode="a") as file:
        file.write("\n" + txt_data)
        print(f"text file {file_path} has been created.")

except FileExistsError:
    print(f"{file_path} already exists")


# EX

employees = [ "Spongebob", "Patrick", "Squidward", "Mr. Krabs", "Sandy" ]

file_path = "employees.txt"
# file_path =  r"C:\Users\Azarnasr\OneDrive\Desktop\2nd Semester\MOCK-Git\employees.txt"

try:
    # with --> when the block ends, Python automatically closes the file
    with open(file_path, "w") as file:
        for employee in employees:
            file.write(employee + "\n") # Write each employee name on a new line -->  the write method is used to write the employee name followed by a newline character to the file
        print(f" txt file {file_path} was created.")

# only valid with "x" mode!
# except FileExistsError:
#     print(f"Error: The file {file_path} already exists.")

except Exception as e:
    print(f"Error {e} occured.")

finally:
    print("File operation completed.")


# .json files -->  JavaScript Object Notation

# A dictionary or anything that uses key: value pairs is the best candidate for JSON.

import json

bikini_bottoms = {
    "Spongebob": {
        "age": 20,
        "position": "Fry Cook",
        "department": "Kitchen"
    },
    "Patrick": {
        "age": 22,
        "position": "Cashier",
        "department": "Front of House"
    },
    "Squidward": {
        "age": 30,
        "position": "Cashier",
        "department": "Front of House"
    },
    "Mr. Krabs": {
        "age": 50,
        "position": "Owner",
        "department": "Management"
    },
    "Sandy": {
        "age": 25,
        "position": "Scientist",
        "department": "Research and Development"
    }
}

file_path = "bikini_bottoms.json"

try:
    with open(file_path, "w") as file:
        # .dump() method is used to write the dictionary to the file in JSON format
        json.dump(bikini_bottoms, file, indent=4)
        # json_string = json.dumps(bikini_bottoms, indent=4) # indent is used to format the JSON string with indentation for better readability
        # for key, value in bikini_bottoms.items():
        #     print(f"{key}: {value}") 
        print(f"JSON file {file_path} was created.")

except Exception as e:
    print(f"Error {e} occured.")

finally:
    print("File operation completed.")


# .csv files --> Comma Separated Values

import csv

# 2D data --> rows and columns
name_list = [["Name", "Age", "Position"],
             ["Spongebob", 20, "Fry Cook"], 
             ["Patrick", 22, "Cashier"], 
             ["Squidward", 30, "Cashier"], 
             ["Mr. Krabs", 50, "Owner"], 
             ["Sandy", 25, "Scientist"]]

file_path = "bikini_bottoms.csv"

try:
    # set the keyword argument of newline to an empty string to prevent extra blank lines in the CSV file on Windows
    with open(file_path, "w", newline= "") as file:
        # .writer() method is used to create a writer object that can write to the file in CSV format
        writer =  csv.writer(file) # writer method give us a new line after each row.
        for row in name_list:
            writer.writerow(row)

        print(f"CSV file {file_path} was created.")

except Exception as e:
    print(f"Error {e} occured.")            

finally:
    print("File operation completed.")

# creating and writing before reading a file
txt_data = "This is some text data that we will write to a file."
file_path = "contents.txt"

# set the mode to be "r" for reading the file. the open function is going to return a file object which we will give a nickname of file. 
# we can use this file object to read the contents of the file. 
# we can use the .read() method to read the entire contents of the file as a string. 
# we can also use the .readlines() method to read the contents of the file as a list of lines. 
# we can also use a for loop to iterate through each line in the file and print it out.

with open(file_path, "w") as file:
    # create the file if it does not exist
    # erase old content if it already exists
    file.write(txt_data) # with the write method you have to add the newline argument to create \n after each line.
    print(txt_data, file=file) 
    print("This is the first line of the file.", file=file)  # the argument file=file tells Python: Do not print to the screen. Print into this file instead.
    print(f"{file_path} was created.")

# Reading the file

file_path ="banana.txt"

try: 
    with open(file_path, "r") as file:
        banana = file.read() # read the entire contents of the file as a string
        print(banana)

except FileNotFoundError:
    print(f"Error: The file {file_path} was not found.")

# what if we don' have permission to read the file?

except PermissionError:
    print(f"Error: You do not have permission to read the file {file_path}.")

# Reading json files

import json

file_path = r"C:\Users\Azarnasr\OneDrive\Desktop\2nd Semester\BRO_CODE\data.json"

try: 
    with open(file_path, 'r') as file:
        data = json.load(file)
        # you can access a value given a key
        print(data["name"])
    


except FileNotFoundError:
    print(f"Error: The file '{file_path}' was not found.")

# Reading .csv files

import csv

file_path = "bikini_bottoms.csv"

try:
    with open(file_path, "r") as file:
        content = csv.reader(file)
        # for a csv file we have to access the data line by line.
        for line in content:
            # first column
            print(line[2])

except FileNotFoundError:
    print(f"{file_path} was not found!")

except PermissionError:
    print(f"You do not have permission to read the file {file_path}.")


# if you want to access an specific row you can convert the csv reader to a list and then access the row by its index.

with open(file_path, 'r') as file:
    content = csv.reader(file)
    converted_list = list(content)
    print(converted_list[0])

# Dates & Times

import datetime
# Aceess the dattime method and call in different methods.

date =  datetime.date(2025, 1, 2)
today = datetime.date.today()

time = datetime.time(12, 30, 45)
now = datetime.datetime.now() # within the datetime module we are accessing the datetime class, and now() method.

# stringformating the date and time --> format specifiers:
# %Y --> year with century as a decimal number 
# %m --> month as a zero-padded decimal number
# %d --> day of the month as a zero-padded decimal number, etc.
now = now.strftime("%H:%M:%S on %B %d, %Y")


target_datetime = datetime.datetime(2030, 1, 2, 12, 30, 45)
current_datetime = datetime.datetime.now()

if target_datetime > current_datetime:
    print("The target date and time is in the future.")

else:
    print("The target date and time is in the past.")

# print(date)
# print(today)
# print(time)
# print(now)

# Python Alarm Clock

import time 
import datetime
import pygame # works with audio files --> pip(Python package manager) install pygame

def set_alarm(alarm_time):
    # string representation of the time in military time format (HH:MM:SS)
    print(f"Alarm set for {alarm_time}.")
    sound_file = r"C:\Users\Azarnasr\Downloads\Wine Glass Shatter.mp3"

if __name__ == "__main__":
    alarm_time = input("Set the alarm time (HH:MM:SS): ")
    set_alarm(alarm_time)

