# Topic: Shopping cart with lists
# Source: TUTORIAL3.py, lines 282-312
# Purpose: Using lists, while True, break, append(), and total calculation.
# Note: Original code/comments preserved. Only this header was added.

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
