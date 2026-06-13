# Topic: Countdown timer loops
# Source: TUTORIAL3.py, lines 168-210
# Purpose: for loops with time.sleep(), reversed countdowns, modulo time conversion, and while-loop alternative.
# Note: Original code/comments preserved. Only this header was added.

# Count Down Timer
import time
time.sleep(3) # pauses the program for 3 seconds
print("Time's Up!")

import time

my_time = int(input("Enter the time in seconds: "))

""" for i in reversed(range(0, my_time)): # reversed() function returns a reversed iterator of the given sequence. In this case, it will reverse the range of numbers from 0 to my_time-1"""
for i in range(my_time, -1 , -1): # range(start, stop, step) --> start point is included, stop point is excluded, step is the increment/decrement
    print(i)
    time.sleep(1) # pauses the program for 1 second
print("Time's Up!")

import time

my_time = int(input("Enter the time in seconds: "))

for i in range(my_time, 0, -1):
    seconds = i % 60
    minutes = (i // 60) % 60
    hours = (i // 3600) % 24
    days = i // 86400
    """ print(f"{hours:02d}:{minutes:02d}:{seconds:02d}") --> the :02d means that the number will be formatted as a 2-digit number, with leading zeros if necessary. For example, if minutes is 5, it will be displayed as 05."""
    print(f"{days}:{hours}:{minutes}:{seconds}") #0:0:0:1
    time.sleep(1)

print("Time's Up!")


"""import time

my_time = int(input("Enter the time in seconds: "))

while my_time > 0:
    seconds = my_time % 60
    minutes = (my_time // 60) % 60
    print(f"00:{minutes:02}:{seconds:02}")
    time.sleep(1)
    my_time -= 1

print("Time's Up!")"""
