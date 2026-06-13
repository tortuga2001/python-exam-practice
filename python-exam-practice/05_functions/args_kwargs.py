# Topic: *args and **kwargs
# Source: TUTORIAL4.py, lines 120-193
# Purpose: Arbitrary positional and keyword arguments, tuple/dictionary behavior, kwargs.items(), and shipping label example.
# Note: Original code/comments preserved. Only this header was added.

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
