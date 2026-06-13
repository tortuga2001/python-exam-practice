# Method len() --> all characters including the whitespace are counted

name = input("Enter your FULL name, please!")
phone_number = input("Enter your phone number, please!")

result = len(name)

"""THE .find() method returns the first occurence of a specific character => the position"""
result = name.find(" ")

""" LAST OCCURENCE OF A CHARACTER IN A STRING => .rfind() method
If python is unable to find a character it will return [-1]"""
result = name.rfind("O")

"""Capitalizes the first letter of the string"""
result = name.capitalize() 

"""Converts all characters to uppercase"""
result = name.upper()  

result = name.isdigit()  # Checks if all characters in the string are digits (returns True or False)

result = name.isalpha()  # Checks if all characters in the string are alphabetic (returns True or False)

result = name.lower()  # Converts all characters to lowercase

result = name.title()  # Capitalizes the first letter of each word in the string

result = name.strip()  # Removes leading and trailing whitespace from the string

result = name.replace(" ", "_")  # Replaces all occurrences of a specified character(LEFTMOST) with another character(RIGHTMOST)

result = phone_number.count("-")  # Counts the number of occurrences of a specified character in the string

print(result)

# A comprehensive list of all string methods
print(help(str)) 

""" EX1: USER INPUT VALIDATION;
1. USERNAME NO MORE THAN 12 CHARACTERS
2. USERNAME MUST NOT CONTAIN ANY SPACES
3. USERNAME MUST NOT CONTAIN ANY DIGITS"""

def validate_username(username):
    if username.find(" ") != -1:
        return False
    elif username.isdigit():
        return False
    elif len(username) > 12:
        return False
    else:
        return True

# Example usage (add this to test the function)
username = input("Enter username:")
if validate_username(username):
    print("Valid username")
else:
    print("Invalid username")



# INDEXING --> access elements in a string using their position [start : step : stop]

credit_number =  input("Enter your credit card number, please!")
print(credit_number[:4]) #starting index is inclusive, and the ending index is exclusive
print(credit_number[5:]) # python assumes the ending index is the end of the string
print(credit_number[-5::2]) # negative indexing starts from the end of the string, and the step of 2 means it will skip every other character
print(credit_number[::-1]) # reverses the string


# Format Specifiers --> format a value based on what flags are inserted

price1 =  3.14159
price2 =  -95564.262464
price3 =  12.34

print(f"Price 1 is ${price1: .2f}") # shows the value with 2 decimal points
print(f"Price 2 is ${price2: 10}") # allocates 10 spaces before that number
print(f"Price 3 is ${price3: .1f}") # shows the value with 1 decimal point
print(f"Price 3 is ${price3: 010.1f}") # zero padding 
print(f"Price 3 is ${price3:<10}") # left-align within 10 spaces
print(f"Price 3 is ${price3:^10}") # center-align within 10 spaces
print(f"Price 3 is ${price3:+}") # positive numbers will have a plus sign, negative numbers will have a minus sign, or you can use a space
print(f"Price 3 is ${price3:-,.2f}") # shows the value with a thousand separator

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


# Pyhton compound interest calculator -->  A =  P(1 + r/n)^(nt)

principle =  0
rate =  0 
time =  0

"""while True:
     principle =  float(input("enter the principle amout:\n"))
     if principle <= 0:
         print("Principle can't be less than or equal to zero, please try again.")
    else:
            break"""
while principle <=  0:
     principle =  float(input("enter the principle amout:\n"))
     if principle <= 0:
         print("Principle can't be less than or equal to zero, please try again.")

while rate <=  0:
     rate =  float(input("enter the rate:\n"))
     if rate <= 0:
         print("rate can't be less than or equal to zero, please try again.")

while time <=  0:
     time =  int(input("enter the time in years:\n"))
     if time <= 0:
         print("time can't be less than or equal to zero, please try again.")

Interest = principle * pow(1 + rate / 100, time)
print(f"The total amount after {time} years is: ${Interest:.2f}")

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

# Count Down Timer
import time
time.sleep(3) # pauses the program for 3 seconds
print("Time's Up!")

import time

my_time = int(input("Enter the time in seconds: "))

""" for i in reversed(range(0, my_time)): # reversed() function returns a reversed iterator of the given sequence. In this case, it will reverse the range of numbers from 0 to my_time-1"""
for i in range(my_time, -1 , -1): # range(start, stop, step) --> start point is included, stop point is excluded, step is the increment/decrement
    print(i)
    time.sleep(1) # pauses the program for 1 second
print("Time's Up!")

import time

my_time = int(input("Enter the time in seconds: "))

for i in range(my_time, 0, -1):
    seconds = i % 60
    minutes = (i // 60) % 60
    hours = (i // 3600) % 24
    days = i // 86400
    """ print(f"{hours:02d}:{minutes:02d}:{seconds:02d}") --> the :02d means that the number will be formatted as a 2-digit number, with leading zeros if necessary. For example, if minutes is 5, it will be displayed as 05."""
    print(f"{days}:{hours}:{minutes}:{seconds}") #0:0:0:1
    time.sleep(1)

print("Time's Up!")


"""import time

my_time = int(input("Enter the time in seconds: "))

while my_time > 0:
    seconds = my_time % 60
    minutes = (my_time // 60) % 60
    print(f"00:{minutes:02}:{seconds:02}")
    time.sleep(1)
    my_time -= 1

print("Time's Up!")"""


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


# COLLECTION --> A single variable that can hold multiple values
# 1. List --> [] ordered, mutable, allows duplicate elements
# 2. Tuple --> () ordered, unchangeable, allows duplicate elements
# 3. Set --> {} unordered, mutable, does not allow duplicate elements (my_set = {"apple", "banana", "orange"})
# 4. Dictionary --> {} unordered, mutable, does not allow duplicate keys, key-value pairs (my_dict = {"name": "Aynaz", "age": 23})

fruits = ["apple", "Annanas", "cetrioli", "carroti"]
print(dir(fruits)) # print all list methods
"""append() → add item
remove() → remove item
pop() → remove by index
sort() → sort list
reverse() → reverse list
index() → find position
count() → count occurrences"""

print(help(fruits)) # help() function --> descripction of the attributes of the methods available 

print(fruits[0])

print(len(fruits)) #len --> number of elements in the function

print("apple" in fruits) # in operator --> Is apple in the fruits?

# Using indecing you can reassign the values in the list
fruits = ["apple", "Annanas", "cetrioli", "carroti"]
# fruits[0] = "pineapple" --> INDEXING

fruits.append("pineapple") # add an element to the ened of the list
fruits.remove("apple")
fruits.insert(0, "pineapple") # using the insert method we can insert a value at a given index
fruits.sort() # order the list in alphabetical order
fruits.reverse()
fruits.clear() # prints an empty list
print(fruits.index("apple")) # NOT FOUND? --> ValueError
for fruit in fruits:
        print(fruit)

# SETS --> will work well when you are working with constants
fruits = {"apple", "Annanas", "cetrioli", "carroti"}
fruits.add("pineapple")
fruits.pop() # will randomly remove whatever elements which is first

# TUPLES --> faster than list
fruits = ("apple", "Annanas", "cetrioli", "carroti")
print(fruits.count("coco"))

# SHOPPING CARD PROGRAM
"""We're not using TUPLES because TUPLES are UNCHANEABLE
SETS are also unordered"""

# create empty lists for foods and prices, and set total to 0
foods = []
prices = []
total = 0

# keep asking the user for a food name until they enter "q" to quit
while True:
    food = input("Enter the name of your favorite food: ")
    if food.lower() == "q":
        break
    # if the food is not "q", ask for its price and store both food and price in the lists
    else:
       price = float(input(f"Enter the price of {food}: $ "))
       foods.append(food)
       prices.append(price)
# after quitting, print a "YOUR CART" header and display all food names in one line
print("------- YOUR CART -------")
# loop through all prices, add them to total, then print the final total

for food in foods:
    print(food, end=" ")

for price in prices:
    total += price

print()
print(f"Your total is ${total:.2f}")


# 2DLISTS: [List1, List2, List3] --> Excell Spreadsheet
#NOTE: Each element represents the column, and each individual list a column
# Examples of one dimensional lists:
fruits =  ["apple", "tomato", "strawberry"]
vegetables = ["salary", "carrots"]
carbs =["bread", "biscuits", "cornetti", "lavash"]

# groceries = [fruits, vegetables, carbs]
groceries = [["apple", "tomato", "strawberry"],
             ["salary", "carrots"],
             ["bread", "biscuits", "cornetti", "lavash"]]

#print(groceries[0][0])

for collection in groceries:
    for food in collection:
        print(food, end=" ")
    print()
    #print(collection)

#EX1: 2D-KEYPAD

# the elements are ordered, unchangeable, and have run faster than a list --> TUPLE

num_pad = ((1, 2, 3), 
           (4, 5, 6), 
           (7, 8, 9), 
           ("*", 0, "#"))

for row in num_pad:
    for num in row:
        print(num, end=" ")
    # By the empty print() we escape the nested loop, and form a rectangular shape!
    print()

# Python Quiz Game

questions = (("What's your name?",  
              "Where are you from?",  
              "what's the name of your pet?", 
              "Are you a goofy person?"))

options = (("A. AYLA", "B. MARIA", "C. BOH", "D. WHY DO YOU CARE?"), 
           ("A. IRAN", "B.  ITALY", "C. GERMANY", "D. GOFFENZOLA"), 
           ("A. PESTE ", "B. BLUB", "C. KHORMA", "D. ADAS"), 
           ("A. MEH ", "B. DEPENDS", "C. chi mikhay", "D. chi mizani"))

answers = ("A", "D", "C", "B")

guesses = []

score = 0

question_num = 0

for question in questions:
    print("-------------------------------------------------")
    print(question)
    for option in options[question_num]:
        print(option)
    
    guess =  input("Enter A, B, C, D\n").upper()
    guesses.append(guess)
    if guess == answers[question_num]:
        score += 1
        print("CORRECT")
    else:
        print("INCORRECT")
        print(f"{answers[question_num]} is the correct answer")
    question_num += 1

print("-------------------------------------------------")
print("-------------------RESULTS-----------------------")
print("-------------------------------------------------")

print("answers: ",  end="")
for answer in answers:
    print(answer, end=" ")
print()

print("guesses: ", end="")
for guess in guesses:
    print(guess,  end=" ")
print()

score = int(score / len(questions) * 100)
print(f"Your score is {score}%")

# DICTIONARY --> A collection of {key:value} pairs --> ordered and changeable. No duplicates

capitals =  {"USA": "Washington D.C.",
             "Indie": "New Delhi",
             "China": "Beijing",
             "Russia": "Moscow"}


#print(dir(capitals)) # shows available methods/attributes of the dictionary
#print(help(ccapitals)) # gives explanation/documentation about that object’s type
#print(capitals.get("Japan"))

if capitals.get("Japan"):
    print("The capital exists")
else:
    print("The capital doesn't exist")
#using the update method we can insert a new key value pair OR update an existing key value pair!
#capitals.update({"Germany": "Berlin"})
#capitals.update({"USA": "LA"})
# with the pop methd you pass in a key inside and then it gets removed from the dic
#capitals.pop("China")
# you don't need to pass in a key it will remove the latest inserted key: value pair
#capitals.popitem()
#capitals.clear()
# to get all the keys within method but not their values

keys = capitals.keys() # keys is an OBJECT that resembles a list
print(keys)

# used in a Loop
keys = capitals.keys()
for key in capitals.keys():
    print(key)

# to get all the values within your dictionary
values =  capitals.values()
#print(values)
for values in capitals.values():
    print(values)

# Items method --> returns a dictionary object which resembles a 2D list of Tuples (items = [(),(),()])
items = capitals.items() # reassigning what is returned to a variable named items
#print(items)
for key, value in capitals.items():  # two counters!!
    print(f"{key}: {value}")

# EX: CONSESSION STAND PROGRAM
# --> tracking a list of items and their associated price

menu = menu = {
    "pizza": 3.00,
    "nachos": 4.50,
    "popcorn": 6.00,
    "fries": 2.50,
    "chips": 1.00,
    "pretzel": 3.50,
    "soda": 3.00,
    "lemonade": 4.25
    }
# to keep track of the users' selected items we create an empty list
cart = []
total = 0

for key, value in menu.items():
    print(f"${key}: ${value}")
print("-------------------------------------------------")

while True:
    food =  input("Enter food (q to quit): ").lower()
    if food == "q":
        break
    # .get() --> ask a dictionary for the value of a key, if the key doesn't exist it will return None
    elif menu.get(food) is not None:
        cart.append(food)   
print("--------------------Your Order----------------------")
for food in cart:
    total += menu[food]
    print(food,  end="")

print()
print(f"Total is : ${total:.2f}")

# RANDOM MODULE
import random
#print(help(random))
low = 1
high = 100

options = ("rock", "paper", "scissors")
cards = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]

#number = rand.randint(low, high)
#number =  random.randint(1, 100)# random whole integers
#number = random.random() # random floating number between 0, 1
#option =  random.choice(options) # random item from a list, tuple, or string
random.shuffle(cards)


#print(number)

#EX: NUMBER GUESSING GAME
import random

lowest =  1
highest = 100

answer = random.randint(lowest, highest)

# KEEP TRACK OF THE WRONG GUESSES
guesses = 0
# user keeps guessing until the app is running
is_running = True
# welcome message:
print("Welcome to the number guessing game!")
print(f"Select a number between {lowest} and {highest}.")

# LOOP to continue the game until the user guesses the correct number
while is_running:
    guess = input("Enter your number\n")

    if guess.isdigit():
        #pass (placeholder for code that will be added later)
        guess =  int(guess)
        guesses += 1
        if guess < lowest or guess > highest:
            print("The num is out of range")
            print(f"Please enter a number between {lowest} and {highest}\n")
        elif guess < answer:
            print("Too low! Try again.\n")
        elif guess > answer:
            print("Too high! Try again.\n") 
        else:
            print("correct!")
            print(f"You got the answer in {guesses} guesses!")
            is_running = False # to stop the game loop
            
    else:
        print("Invalid input!")
        print(f"Please enter a number between {lowest} and {highest}\n")

                      

#print(answer)

#EX: ROCK PAPER SCISSORS GAME
import random
options = ("rock", "paper", "scissors") #unchangeable collection of options
player = None
computer =  random.choice(options) # computer randomly selects an option from the options tuple

player = input("Enter rock, paper, or scissors:\n").lower()

print(f"player: {player}")
print(f"computer: {computer}")


# DICE ROLLING APP
import random

print("\u25CF \u250C \u2500 \u2510 \u2502 \u2514 \u2518")
# the unicode characters are [●, ┌, ─, ┐, │, └, ┘]

dice_art = {
    1: [
        "┌─────┐",
        "│     │",
        "│  ●  │",
        "│     │",
        "└─────┘"
    ],
    2: [
        "┌─────┐",
        "│ ●   │",
        "│     │",
        "│   ● │",
        "└─────┘"
    ],
    3: [
        "┌─────┐",
        "│ ●   │",
        "│  ●  │",
        "│   ● │",
        "└─────┘"
    ],
    4: [
        "┌─────┐",
        "│ ● ● │",
        "│     │",
        "│ ● ● │",
        "└─────┘"
    ],
    5: [
        "┌─────┐",
        "│ ● ● │",
        "│  ●  │",
        "│ ● ● │",
        "└─────┘"
    ],
    6: [
        "┌─────┐",
        "│ ● ● │",
        "│ ● ● │",
        "│ ● ● │",
        "└─────┘"
    ]
}


dice = [] # create a list of numbers between 1 and 6
total = 0
num_of_dice = int(input("Enter the number of dice you want to roll (1-6):\n"))

for die in range(num_of_dice):
    dice.append(random.randint(1, 6)) 
#print(dice) # print the list of numbers between 1 and 6 that were randomly generated

# outer: number of dice + inner : printing every tuple
"""for die in range(num_of_dice):
    for line in dice_art.get(dice[die]):
        print(line)"""


for line in range(5):
    for die in dice:
        # Because dice_art.get(die) gives the whole drawing, but [line] picks one row of that drawing. 
        # Without [line], you get the whole list
        # Index operator --> It is used to access one specific item inside a sequence, like a list or string.
        print(dice_art.get(die)[line], end="") # type: ignore
    print()

        
for die in dice:
    total += die
print(f"The total number rolled is: {total}")

