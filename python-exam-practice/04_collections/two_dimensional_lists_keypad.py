# Topic: 2D lists and tuples
# Source: TUTORIAL3.py, lines 315-348
# Purpose: Nested collections, grocery matrix, tuple keypad, and nested iteration.
# Note: Original code/comments preserved. Only this header was added.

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
