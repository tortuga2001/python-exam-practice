# Topic: Slot machine
# Source: TUTORIAL4.py, lines 422-516
# Purpose: Functions, random.choice(), list comprehension, join(), betting loop, payout logic, continue, and return.
# Note: Original code/comments preserved. Only this header was added.

# Python Slot Machine
import random

def spin_row():
    # we generate a list because a list is ordered and we can access the elements by indexing
    symbols = ["🍒", "🍋", "🍊", "🍉", "💎"]

    """results = []
    for symbol in symbols:
        results.append(random.choice(symbols))
    return results"""

    # LIST COMPREHENSION
    # for every iteration(_) in range 3 return a random symbol from the previous list.
    return [random.choice(symbols) for _ in range(3)]

def print_row(row):
    # by the join method we take our iterable(in case a list) and we concatenate each element with a spcae.
    print(" | ".join(row))

def get_payout(row, bet):
    if row[0] == row[1] == row[2]:
        if row[0] == '💎':
            return bet * 10
        elif row[0] == '🍉':
            return bet * 5
        elif row[0] == '🍊':
            return bet * 2
        elif row[0] == '🍋':
            return bet * 1
        elif row[0] == '🍒':
            return bet * 1
    return 0

def main():
    balance = 100
    print("Welcome to the Python Slot Machine!")
    # widow shortcut for emoji --> win + semicolon
    print("Symbols: 🍒 🍋 🍊 🍉 💎")    

    while balance > 0:
        print(f"Current balance: ${balance:.2f}")

        bet =  input("Enter your bet amount: ")
        # we can not use isdigit() while typecasting the user input to float or int 'cause it only works with strings.
        if not bet.isdigit():
            print("Invalid bet amount, please enter a number.")
            # continue will skip the current iteration of this loop and start from the beginning.
            continue
        
        bet = int(bet)
        
        if bet > balance:
            print("Insufficient funds DUDE!")
            # continue --> Skip the rest of this loop iteration and start the next one.
            continue

        if bet <= 0:
           print("bet must be greater equal to zero!")
           continue 

        balance -= bet

        row = spin_row()
        #print(row)
        print("Spinning...\n")
        # we pass in the row arg that is returned to us after we spin the row.
        print_row(row)

        payout = get_payout(row, bet)

        if payout > 0:
            print(f"You WON! You got a payout of ${payout:.2f}!")
        else:
            print("Sorry, you lost this round.")

        balance += payout

        play_again = input("Do you want to play again? (y/n): ")

        if play_again.lower() != "y":
            print("Thanks for playing! Goodbye!")
            break
        else:
            print("\nStarting a new round...\n")
    print("************************************************")
    print(f"Game over! Your final balance is ${balance:.2f}.")
    print("************************************************")

if __name__ == "__main__":
    main()

# NOTE:  continue --> stop the current loop and start the next
#        return -->  exits the current function and returns a value (if any) to the caller.
