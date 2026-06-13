# Topic: Shopping cart basic
# Source: TUTORIAL1.py, lines 19-32
# Purpose: item, price, quantity, total cost, and formatted money output.
# Note: Original code/comments preserved. Only this header was added.

# EX2: Shopping Cart Program
"""  item/price/quantity-of-items """

item = input("What item would you like to buy?: ")

""" we might have dollars and cents, so we need to use float()"""
price = float(input("What is the price?:"))

""" quantities should be whole numbers, so we cast the input as int()"""
quantity = int(input("How many would you like to buy?:"))

total_cost = quantity * price

print(f"You have bought {quantity} {item}(s) for a total cost of ${total_cost:.2f}")
