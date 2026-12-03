# Q7. Write a program to calculate the factorial of a number using the math module.

import math

n = int(input("Number: "))
if n >= 0:
    print(math.factorial(n))
else:
    print("Not possible for negative")
