# Topic: Compound interest calculator
# Source: TUTORIAL3.py, lines 117-145
# Purpose: while-loop validation and final amount calculation.
# Note: Original code/comments preserved. Only this header was added.

# Pyhton compound interest calculator -->  A =  P(1 + r/n)^(nt)

principle =  0
rate =  0 
time =  0

"""while True:
     principle =  float(input("enter the principle amout:\n"))
     if principle <= 0:
         print("Principle can't be less than or equal to zero, please try again.")
    else:
            break"""
while principle <=  0:
     principle =  float(input("enter the principle amout:\n"))
     if principle <= 0:
         print("Principle can't be less than or equal to zero, please try again.")

while rate <=  0:
     rate =  float(input("enter the rate:\n"))
     if rate <= 0:
         print("rate can't be less than or equal to zero, please try again.")

while time <=  0:
     time =  int(input("enter the time in years:\n"))
     if time <= 0:
         print("time can't be less than or equal to zero, please try again.")

Interest = principle * pow(1 + rate / 100, time)
print(f"The total amount after {time} years is: ${Interest:.2f}")
