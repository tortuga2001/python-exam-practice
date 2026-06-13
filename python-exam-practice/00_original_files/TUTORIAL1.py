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

# EX2: Shopping Cart Program
"""  item/price/quantity-of-items """

item = input("What item would you like to buy?: ")

""" we might have dollars and cents, so we need to use float()"""
price = float(input("What is the price?:"))

""" quantities should be whole numbers, so we cast the input as int()"""
quantity = int(input("How many would you like to buy?:"))

total_cost = quantity * price

print(f"You have bought {quantity} {item}(s) for a total cost of ${total_cost:.2f}")

# EX3: MADLIBS
""" MADLIBS is a word game where you create a story by filling in the blanks with different types of words (nouns, verbs, adjectives, etc.)"""
""" Print the text with the blanks."""
print("Last night, I went to a(n) (1. Adjective) haunted house. As I walked in, I saw a ghostly (2. Noun) that made me (3. Verb)! I tried to run away, but I tripped over a (4. Type of Food). I finally escaped, but I left my (5. Part of Body) behind! It was truly a (6. Noun) experience, and I will never go back to that (7. Adjective) place.")

blank_one = input("Enter an adjective:")
blank_two = input("Enter a noun:")
blank_three = input("Enter a verb:")
blank_four = input("Enter a Type of Food:")
blank_five = input("Enter a body part:")
blank_six = input("enter a noun:")
blank_seven = input("Enter an adjective:")

