# Topic: Lists, tuples, sets
# Source: TUTORIAL3.py, lines 235-280
# Purpose: Collection types and core methods such as append(), remove(), insert(), sort(), reverse(), clear(), add(), pop(), count().
# Note: Original code/comments preserved. Only this header was added.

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
