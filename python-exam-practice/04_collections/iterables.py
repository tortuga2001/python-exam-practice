# Topic: Iterables
# Source: TUTORIAL4.py, lines 195-223
# Purpose: Looping over lists, reversed lists, sets, strings, and dictionaries.
# Note: Original code/comments preserved. Only this header was added.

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
