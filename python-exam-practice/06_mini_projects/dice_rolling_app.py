# Topic: Dice rolling app
# Source: TUTORIAL3.py, lines 559-637
# Purpose: Dictionary-based dice art, random dice values, nested loops, indexing, and total calculation.
# Note: Original code/comments preserved. Only this header was added.

# DICE ROLLING APP
import random

print("\u25CF \u250C \u2500 \u2510 \u2502 \u2514 \u2518")
# the unicode characters are [●, ┌, ─, ┐, │, └, ┘]

dice_art = {
    1: [
        "┌─────┐",
        "│     │",
        "│  ●  │",
        "│     │",
        "└─────┘"
    ],
    2: [
        "┌─────┐",
        "│ ●   │",
        "│     │",
        "│   ● │",
        "└─────┘"
    ],
    3: [
        "┌─────┐",
        "│ ●   │",
        "│  ●  │",
        "│   ● │",
        "└─────┘"
    ],
    4: [
        "┌─────┐",
        "│ ● ● │",
        "│     │",
        "│ ● ● │",
        "└─────┘"
    ],
    5: [
        "┌─────┐",
        "│ ● ● │",
        "│  ●  │",
        "│ ● ● │",
        "└─────┘"
    ],
    6: [
        "┌─────┐",
        "│ ● ● │",
        "│ ● ● │",
        "│ ● ● │",
        "└─────┘"
    ]
}


dice = [] # create a list of numbers between 1 and 6
total = 0
num_of_dice = int(input("Enter the number of dice you want to roll (1-6):\n"))

for die in range(num_of_dice):
    dice.append(random.randint(1, 6)) 
#print(dice) # print the list of numbers between 1 and 6 that were randomly generated

# outer: number of dice + inner : printing every tuple
"""for die in range(num_of_dice):
    for line in dice_art.get(dice[die]):
        print(line)"""


for line in range(5):
    for die in dice:
        # Because dice_art.get(die) gives the whole drawing, but [line] picks one row of that drawing. 
        # Without [line], you get the whole list
        # Index operator --> It is used to access one specific item inside a sequence, like a list or string.
        print(dice_art.get(die)[line], end="") # type: ignore
    print()

        
for die in dice:
    total += die
print(f"The total number rolled is: {total}")
