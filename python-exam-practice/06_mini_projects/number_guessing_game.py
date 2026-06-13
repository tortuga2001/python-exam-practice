# Topic: Number guessing game
# Source: TUTORIAL3.py, lines 503-545
# Purpose: random.randint(), input validation with isdigit(), while loop, and guess counting.
# Note: Original code/comments preserved. Only this header was added.

#EX: NUMBER GUESSING GAME
import random

lowest =  1
highest = 100

answer = random.randint(lowest, highest)

# KEEP TRACK OF THE WRONG GUESSES
guesses = 0
# user keeps guessing until the app is running
is_running = True
# welcome message:
print("Welcome to the number guessing game!")
print(f"Select a number between {lowest} and {highest}.")

# LOOP to continue the game until the user guesses the correct number
while is_running:
    guess = input("Enter your number\n")

    if guess.isdigit():
        #pass (placeholder for code that will be added later)
        guess =  int(guess)
        guesses += 1
        if guess < lowest or guess > highest:
            print("The num is out of range")
            print(f"Please enter a number between {lowest} and {highest}\n")
        elif guess < answer:
            print("Too low! Try again.\n")
        elif guess > answer:
            print("Too high! Try again.\n") 
        else:
            print("correct!")
            print(f"You got the answer in {guesses} guesses!")
            is_running = False # to stop the game loop
            
    else:
        print("Invalid input!")
        print(f"Please enter a number between {lowest} and {highest}\n")

                      

#print(answer)
