# Topic: Default arguments and timers
# Source: TUTORIAL4.py, lines 56-89
# Purpose: Default parameter values, overriding defaults, and timer functions.
# Note: Original code/comments preserved. Only this header was added.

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
