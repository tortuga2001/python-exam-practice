# Topic: Reading files, JSON, and CSV
# Source: TUTORIAL4.py, lines 946-1024
# Purpose: read(), json.load(), csv.reader(), iterating rows, converting reader to list, and file errors.
# Note: Original code/comments preserved. Only this header was added.

# creating and writing before reading a file
txt_data = "This is some text data that we will write to a file."
file_path = "contents.txt"

# set the mode to be "r" for reading the file. the open function is going to return a file object which we will give a nickname of file. 
# we can use this file object to read the contents of the file. 
# we can use the .read() method to read the entire contents of the file as a string. 
# we can also use the .readlines() method to read the contents of the file as a list of lines. 
# we can also use a for loop to iterate through each line in the file and print it out.

with open(file_path, "w") as file:
    # create the file if it does not exist
    # erase old content if it already exists
    file.write(txt_data) # with the write method you have to add the newline argument to create \n after each line.
    print(txt_data, file=file) 
    print("This is the first line of the file.", file=file)  # the argument file=file tells Python: Do not print to the screen. Print into this file instead.
    print(f"{file_path} was created.")

# Reading the file

file_path ="banana.txt"

try: 
    with open(file_path, "r") as file:
        banana = file.read() # read the entire contents of the file as a string
        print(banana)

except FileNotFoundError:
    print(f"Error: The file {file_path} was not found.")

# what if we don' have permission to read the file?

except PermissionError:
    print(f"Error: You do not have permission to read the file {file_path}.")

# Reading json files

import json

file_path = r"C:\Users\Azarnasr\OneDrive\Desktop\2nd Semester\BRO_CODE\data.json"

try: 
    with open(file_path, 'r') as file:
        data = json.load(file)
        # you can access a value given a key
        print(data["name"])
    


except FileNotFoundError:
    print(f"Error: The file '{file_path}' was not found.")

# Reading .csv files

import csv

file_path = "bikini_bottoms.csv"

try:
    with open(file_path, "r") as file:
        content = csv.reader(file)
        # for a csv file we have to access the data line by line.
        for line in content:
            # first column
            print(line[2])

except FileNotFoundError:
    print(f"{file_path} was not found!")

except PermissionError:
    print(f"You do not have permission to read the file {file_path}.")


# if you want to access an specific row you can convert the csv reader to a list and then access the row by its index.

with open(file_path, 'r') as file:
    content = csv.reader(file)
    converted_list = list(content)
    print(converted_list[0])
