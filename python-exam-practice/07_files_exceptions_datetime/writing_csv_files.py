# Topic: Writing CSV files
# Source: TUTORIAL4.py, lines 916-944
# Purpose: csv.writer(), writerow(), 2D list rows/columns, newline="".
# Note: Original code/comments preserved. Only this header was added.

# .csv files --> Comma Separated Values

import csv

# 2D data --> rows and columns
name_list = [["Name", "Age", "Position"],
             ["Spongebob", 20, "Fry Cook"], 
             ["Patrick", 22, "Cashier"], 
             ["Squidward", 30, "Cashier"], 
             ["Mr. Krabs", 50, "Owner"], 
             ["Sandy", 25, "Scientist"]]

file_path = "bikini_bottoms.csv"

try:
    # set the keyword argument of newline to an empty string to prevent extra blank lines in the CSV file on Windows
    with open(file_path, "w", newline= "") as file:
        # .writer() method is used to create a writer object that can write to the file in CSV format
        writer =  csv.writer(file) # writer method give us a new line after each row.
        for row in name_list:
            writer.writerow(row)

        print(f"CSV file {file_path} was created.")

except Exception as e:
    print(f"Error {e} occured.")            

finally:
    print("File operation completed.")
