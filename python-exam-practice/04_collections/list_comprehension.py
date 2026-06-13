# Topic: List comprehension
# Source: TUTORIAL4.py, lines 270-311
# Purpose: Creating lists with comprehensions and conditions for doubles, triples, squares, uppercase strings, positives, evens, odds, and passing grades.
# Note: Original code/comments preserved. Only this header was added.

# List comprehension --> a concise way to create lists [expression for value in iterable if condition]

doubles =  []
for x in range(1, 11):
    doubles.append(x  * 2)
print(doubles)

# using list comprehension

doubles = [x * 2 for x in range(1, 11)]
print(doubles)

triples = [y * 3 for y in range(1, 11)]
print(triples)

squares = [z ** 2 for z in range(1, 11)]
print(squares)

# string comprehension

fruits = ["apple", "banana", "cherry"]
# Also you can replace our iterables of fruits with the list but it reduces  the readability of the code
fruits = [fruit.upper() for fruit in fruits]
print(fruits)

fruits_chars = [fruit[0] for fruit in fruits]
print(fruits_chars)

# Let's work with conditional list comprehension
numbers = [1, 2, -3, -4, -5, 6, 7, 8, 9, 10]

positive_nums = [num for num in numbers if num >= 0]
even_nums = [num for num in numbers if num % 2 == 0]
odd_nums =  [num for num in numbers if num % 2 != 0 or num % 2 == 1]
print(positive_nums)
print(even_nums)
print(odd_nums)

# passing grades
grades = [85, 92, 78, 90, 88, 95, 80, 55, 60, 45, 70, 82]
passing_grades =  [grade for grade in grades if grade >= 60 and grade <= 100]
print(passing_grades)
