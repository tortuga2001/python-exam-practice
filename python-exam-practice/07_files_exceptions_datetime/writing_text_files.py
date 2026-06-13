# Topic: Writing text files
# Source: TUTORIAL4.py, lines 780-862
# Purpose: open() modes, writing/appending text files, writing lists line by line, with blocks, try/except/finally.
# Note: Original code/comments preserved. Only this header was added.

# Writing output files (.txt, .csv, .json, .xml, etc.)

# Plain text files (.txt)
txt_data = "I like burrata!"

# relative vs absolute file paths --> Relative path = “start from where I am now”
#                                     Absolute path = “go to this exact location”
#                                     "tester.txt" is relative
#                                     "stuff/tester.txt" is relative
#                                     "C:\\...\\stuff\\tester.txt" is absolute


# file_path = "output.txt" # relative path
file_path = r"C:\Users\Azarnasr\OneDrive\Desktop\2nd Semester\BRO_CODE\output.txt" # absolute path

# create a file
# "x" mode = create a new file, if the file already exists, it will raise an error
# "w" mode = create a new file, if the file already exists, it will overwrite the existing file
# "a" mode = create a new file, if the file already exists, it will append to the existing file
# "r" mode = read the file, if the file does not exist, it will raise an error

try:
    with open(file=file_path, mode="a") as file:
        file.write(txt_data)
        print(f"text file {file_path} has been created.")

except FileExistsError:
    print(f"{file_path} already exists")

# Writing output files (.txt, .csv, .json, .xml, etc.)

# Plain text files (.txt)
txt_data = "I like burrata!"

# relative vs absolute file paths --> Relative path = “start from where I am now”
#                                     Absolute path = “go to this exact location”
#                                     "tester.txt" is relative
#                                     "stuff/tester.txt" is relative
#                                     "C:\\...\\stuff\\tester.txt" is absolute


# file_path = "output.txt" # relative path
file_path = r"C:\Users\Azarnasr\OneDrive\Desktop\2nd Semester\BRO_CODE\output.txt" # absolute path

# create a file
# "x" mode = create a new file, if the file already exists, it will raise an error
# "w" mode = create a new file, if the file already exists, it will overwrite the existing file
# "a" mode = create a new file, if the file already exists, it will append to the existing file
# "r" mode = read the file, if the file does not exist, it will raise an error

try:
    with open(file=file_path, mode="a") as file:
        file.write("\n" + txt_data)
        print(f"text file {file_path} has been created.")

except FileExistsError:
    print(f"{file_path} already exists")


# EX

employees = [ "Spongebob", "Patrick", "Squidward", "Mr. Krabs", "Sandy" ]

file_path = "employees.txt"
# file_path =  r"C:\Users\Azarnasr\OneDrive\Desktop\2nd Semester\MOCK-Git\employees.txt"

try:
    # with --> when the block ends, Python automatically closes the file
    with open(file_path, "w") as file:
        for employee in employees:
            file.write(employee + "\n") # Write each employee name on a new line -->  the write method is used to write the employee name followed by a newline character to the file
        print(f" txt file {file_path} was created.")

# only valid with "x" mode!
# except FileExistsError:
#     print(f"Error: The file {file_path} already exists.")

except Exception as e:
    print(f"Error {e} occured.")

finally:
    print("File operation completed.")
