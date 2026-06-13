# Topic: Dictionaries
# Source: TUTORIAL3.py, lines 403-447
# Purpose: Dictionary get(), update(), pop(), popitem(), clear(), keys(), values(), items(), and key/value loops.
# Note: Original code/comments preserved. Only this header was added.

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
