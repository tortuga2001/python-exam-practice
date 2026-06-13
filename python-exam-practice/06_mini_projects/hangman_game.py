# Topic: Hangman game
# Source: TUTORIAL4.py, lines 572-702
# Purpose: Imported word list, dictionary art, functions, sets, input validation, wrong guesses, and game loop.
# Note: Original code/comments preserved. Only this header was added.
# Extra note: wordslist4.py was not included in the uploaded zip.

# Hangmaan Game

from wordslist4 import words
import random

# words = ("python", "programming", "hangman", "challenge", "developer", "function", "variable", "iteration", "condition", "syntax")


hangman_art = {
    0: [
        "**********",
        "",
        "",
        "",
        "",
        "**********"
    ],
    1: [
        "**********",
        "",
        " O",
        "",
        "",
        "**********"
    ],
    2: [
        "**********",
        "",
        " O",
        " |",
        "",
        "**********"
    ],
    3: [
        "**********",
        "",
        " O",
        "/|",
        "",
        "**********"
    ],
    4: [
        "**********",
        "",
        " O",
        "/|\\",
        "",
        "**********"
    ],
    5: [
        "**********",
        "",
        " O",
        "/|\\",
        "/",
        "**********"
    ],
    6: [
        "**********",
        "",
        " O",
        "/|\\",
        "/ \\",
        "**********"
    ]
}


def display_hangman(wrong_guesses):
    for line in hangman_art[wrong_guesses]:
        print(line)

def display_hint(hint):
    # show the current hint to the player
    print(" ".join(hint))

def display_answer(answer):
    print(" ".join(answer))    

def main():
    answer =  random.choice(words)
    # print(answer)

    hint = ["_"] *len(answer)
    # print(hint)

    wrong_guesses = 0
    # set to store guessed letters
    guessed_letters = set()
    is_running = True


    while is_running:
        display_hangman(wrong_guesses)
        display_hint(hint)
        # display_answer(answer)
        guess = input("Guess a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter.")
            continue
        if guess in guessed_letters:
            print(f"{guess} is already guessed. Try another letter.")
            # continue --> to skip the current loop iteration
            continue
        # the .add() method adds an element to a set if the elemet is present it remains unchanged.
        guessed_letters.add(guess)
        

        if guess in answer:
            for i in range(len(answer)):
                if answer[i] == guess:
                    hint[i] = guess
        
        else:
            wrong_guesses += 1

        if "_" not in hint:
            display_hangman(wrong_guesses)
            display_answer(answer)
            print("Congratulations! You guessed the word!")
            is_running = False

        elif wrong_guesses >= len(hangman_art) - 1:
            display_hangman(wrong_guesses)
            display_answer(answer)
            print("Sorry, you ran out of guesses. The word was:", answer)
            is_running = False

if __name__ == "__main__":
    main()
