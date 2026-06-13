# Topic: Madlibs file version
# Source: TUTORIAL2.py, lines 1-16
# Purpose: Function structure and reading story.txt with open().
# Note: Original code/comments preserved. Only this header was added.
# Extra note: story.txt was not included in the uploaded zip.

# EX3: MADLIBS
""" MADLIBS is a word game where you create a story by filling in the blanks with different types of words (nouns, verbs, adjectives, etc.)"""

def main():
    with open("story.txt", "r", encoding="utf-8") as f:
        print(f.read())

def use_input():
    blank_one = input("Enter an adjective:")
    blank_two = input("Enter a noun:")
    blank_three = input("Enter a verb:")
    blank_four = input("Enter a Type of Food:")
    blank_five = input("Enter a body part:")
    blank_six = input("enter a noun:")
    blank_seven = input("Enter an adjective:")
