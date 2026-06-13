# Topic: File detection and paths
# Source: TUTORIAL4.py, lines 725-778
# Purpose: os.path.exists(), isfile(), isdir(), raw strings, relative/absolute path notes.
# Note: Original code/comments preserved. Only this header was added.

# Python file detection

# os --> operating system module
import os

file_path = "tester.txt"
# file_path2 = "stuff/tester.txt"

# return a boolean indicating whether the file exists or not
if os.path.exists(file_path):
    print(f"{file_path} exists!")
else:
    print(f"{file_path} does not exist!")

"""if os.path.exists(file_path2):
    print(f"{file_path2} exists!")
else:
    print(f"{file_path2} does not exist!")"""

import os

# "meow.txt"
file_path =  r"C:\Users\Azarnasr\OneDrive\Desktop\2nd Semester\MOCK-Git\stuff\meow.txt"
# file_path = "C:/Users/Azarnasr/OneDrive/Desktop/2nd Semester/MOCK-Git/stuff/meow.txt" 
# you can use either forward slashes or double back slashes or r before the string to indicate a raw string, which treats backslashes as literal characters and prevents them from being interpreted as escape characters.

if os.path.exists(file_path):
    print(f"{file_path} exists!")


else:
    print("The location does not exist!")


# EX

import os

# "meow.txt"
file_path =  r"C:\Users\Azarnasr\OneDrive\Desktop\2nd Semester\MOCK-Git\stuff\meow.txt"
# file_path = "C:/Users/Azarnasr/OneDrive/Desktop/2nd Semester/MOCK-Git/stuff/meow.txt" 
# you can use either forward slashes or double back slashes or r before the string to indicate a raw string, which treats backslashes as literal characters and prevents them from being interpreted as escape characters.

if os.path.exists(file_path):
    print(f"{file_path} exists!")

    if os.path.isfile(file_path):
        print(f"{file_path} is a file.")
    elif os.path.isdir(file_path):
        print(f"{file_path} is a directory.") # Change the current path before testing this case

else:
    print("The location does not exist!")
