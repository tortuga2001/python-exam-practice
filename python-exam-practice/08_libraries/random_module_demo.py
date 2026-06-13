# Topic: Random module demo
# Source: TUTORIAL3.py, lines 485-502
# Purpose: random.randint(), random.random(), random.choice(), random.shuffle() notes and examples.
# Note: Original code/comments preserved. Only this header was added.

# RANDOM MODULE
import random
#print(help(random))
low = 1
high = 100

options = ("rock", "paper", "scissors")
cards = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]

#number = rand.randint(low, high)
#number =  random.randint(1, 100)# random whole integers
#number = random.random() # random floating number between 0, 1
#option =  random.choice(options) # random item from a list, tuple, or string
random.shuffle(cards)


#print(number)
