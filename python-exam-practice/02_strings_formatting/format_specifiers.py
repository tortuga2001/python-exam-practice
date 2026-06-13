# Topic: Format specifiers
# Source: TUTORIAL3.py, lines 73-86
# Purpose: f-string formatting: decimal places, width, zero padding, alignment, signs, and thousand separators.
# Note: Original code/comments preserved. Only this header was added.

# Format Specifiers --> format a value based on what flags are inserted

price1 =  3.14159
price2 =  -95564.262464
price3 =  12.34

print(f"Price 1 is ${price1: .2f}") # shows the value with 2 decimal points
print(f"Price 2 is ${price2: 10}") # allocates 10 spaces before that number
print(f"Price 3 is ${price3: .1f}") # shows the value with 1 decimal point
print(f"Price 3 is ${price3: 010.1f}") # zero padding 
print(f"Price 3 is ${price3:<10}") # left-align within 10 spaces
print(f"Price 3 is ${price3:^10}") # center-align within 10 spaces
print(f"Price 3 is ${price3:+}") # positive numbers will have a plus sign, negative numbers will have a minus sign, or you can use a space
print(f"Price 3 is ${price3:-,.2f}") # shows the value with a thousand separator
