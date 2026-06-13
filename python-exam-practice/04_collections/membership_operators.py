# Topic: Membership operators
# Source: TUTORIAL4.py, lines 224-267
# Purpose: Using in and not in with strings, sets, dictionaries, and validation checks.
# Note: Original code/comments preserved. Only this header was added.

# Membership operator --> in / not in
# value / variable can be found in the sequence or not (string, list, tuple, set, dictionary)

word = "banana"

letter = input("guess the letter in the secret word: ")

if letter in word:
    print(f"Yes, {letter} is in the word!")
else:
    print(f"No, {letter} is not in the word!")

# creat a set of students
students = {"Alice", "Bob", "Charlie"}

student =  input("Enter the name of the student: ")

if student in students:
    print(f"{student} is in the class!")
else:
    print(f"{student} is not in the class!")

# create a dictionary of student grades
grades = {"Alice": "A", "Bob": "B", "Charlie": "C"}

student = input("Enter the name of the student: ")

if student in grades:
    # indexing the dictionary will retrieve the value associated with the key (student)
    print(f"{student} got a grade of {grades[student]}")

else:
    print(f"{student} is not in the class!")


email =  "bawrawn8012@gmail.com"

if "@" in email and "." in email:
    print("Valid email address")
else:
    print("Invalid email address")


# NOTE: The membership operators will return a boolean wheather a value/ variable is in a sequence or not.
