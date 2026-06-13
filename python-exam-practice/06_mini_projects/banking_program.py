# Topic: Banking program
# Source: TUTORIAL4.py, lines 367-420
# Purpose: show_balance(), deposit(), withdraw(), main menu loop, balance updates, and __main__ guard.
# Note: Original code/comments preserved. Only this header was added.

# EX: Banking program

def show_balance(balance):
    print(f"Your balance is ${balance:.2f}")
def deposit():
    amount =  float(input("Enter the amount to deposit: "))
    if amount < 0:
        print("That's not a valid amount, please try again.")
        # we return 0 here because we don't want to change the balance if the user enters an invalid amount.
        return 0
    else:
        return amount
def withdraw(balance):
    amount =  float(input("Enter the amount to withdraw: "))
    if amount > balance:
        print("Insufficient funds, please try again.")
        return 0 
    elif amount < 0:
        print("amount must be greater than 0, please try again.")
        return 0
    else:
        return amount

def main():
    balance =  0
    is_running = True

    while is_running:
        print("**********************************")
        print("          Banking program         ")
        print("1.         Show Balance           ")
        print("2.           Deposit              ")
        print("3.          Withdraw              ")
        print("4.           Exit                 ")
        print("**********************************")

        choice = input("enter your choice (1-4): ")

        if choice == "1":
            show_balance(balance)
        elif choice == "2":
            balance += deposit()
        elif choice == "3":
            balance -=withdraw(balance)
        elif choice == "4":
            print("Thank you for using the banking program!")
            is_running = False
        else:
            print("Invalid choice, please try again.")

# the following means that this program can be imported as a module or run as a standalone program.
if __name__ == "__main__":
    main()
