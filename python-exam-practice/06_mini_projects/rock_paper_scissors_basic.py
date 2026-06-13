# Topic: Rock paper scissors basic
# Source: TUTORIAL3.py, lines 547-557
# Purpose: random.choice() and comparing player/computer selections.
# Note: Original code/comments preserved. Only this header was added.
# Extra note: This snippet only chooses/prints values; winner logic is not included in the source lines.

#EX: ROCK PAPER SCISSORS GAME
import random
options = ("rock", "paper", "scissors") #unchangeable collection of options
player = None
computer =  random.choice(options) # computer randomly selects an option from the options tuple

player = input("Enter rock, paper, or scissors:\n").lower()

print(f"player: {player}")
print(f"computer: {computer}")
