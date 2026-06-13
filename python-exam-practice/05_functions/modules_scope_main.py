# Topic: Modules, scope, and __main__
# Source: TUTORIAL4.py, lines 324-364
# Purpose: Importing math, module notes, variable scope, LEGB, and if __name__ == "__main__".
# Note: Original code/comments preserved. Only this header was added.

# MODULES 

# print(help(math)) # built-in module that provides mathematical functions and constants
import math
#import math as m # aliasing
#from math import sqrt # importing specific function from a module

a, b, c, d, e = 1, 2, 3, 4, 5

print(math.e ** a)
print(math.e ** b)
print(math.e ** c)
print(math.e ** d)
print(math.e ** e)


# Let's creat a MODULE 
pass


# VARIABLE SCOPE --> the region of the program where a variable is defined and can be accessed
# SCOPE RESOLUT --> LEGB --> Local, Enclosing, Global, Built-in

def func1():
    a =  1
    print(a)

def func2():
    b =  2
    print(b) # can't access a because of variable scope, a is local to func1 and b is local to func2

func1()
func2()

# Double UNDERscore --> dunder --> __name__ == __main__

def main():
    print("This is the main function.")

if __name__ == '__main__':
    main()
