# Topic: Writing JSON files
# Source: TUTORIAL4.py, lines 864-914
# Purpose: json.dump(), dictionaries as JSON data, indent, and file operation handling.
# Note: Original code/comments preserved. Only this header was added.

# .json files -->  JavaScript Object Notation

# A dictionary or anything that uses key: value pairs is the best candidate for JSON.

import json

bikini_bottoms = {
    "Spongebob": {
        "age": 20,
        "position": "Fry Cook",
        "department": "Kitchen"
    },
    "Patrick": {
        "age": 22,
        "position": "Cashier",
        "department": "Front of House"
    },
    "Squidward": {
        "age": 30,
        "position": "Cashier",
        "department": "Front of House"
    },
    "Mr. Krabs": {
        "age": 50,
        "position": "Owner",
        "department": "Management"
    },
    "Sandy": {
        "age": 25,
        "position": "Scientist",
        "department": "Research and Development"
    }
}

file_path = "bikini_bottoms.json"

try:
    with open(file_path, "w") as file:
        # .dump() method is used to write the dictionary to the file in JSON format
        json.dump(bikini_bottoms, file, indent=4)
        # json_string = json.dumps(bikini_bottoms, indent=4) # indent is used to format the JSON string with indentation for better readability
        # for key, value in bikini_bottoms.items():
        #     print(f"{key}: {value}") 
        print(f"JSON file {file_path} was created.")

except Exception as e:
    print(f"Error {e} occured.")

finally:
    print("File operation completed.")
