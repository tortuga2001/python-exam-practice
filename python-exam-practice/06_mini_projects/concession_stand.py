# Topic: Concession stand
# Source: TUTORIAL3.py, lines 449-483
# Purpose: Dictionary menu, cart list, while loop, get(), and total calculation.
# Note: Original code/comments preserved. Only this header was added.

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
