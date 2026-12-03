# Q6. Write a program to calculate the square root of a number using the math module.

import math

n = float(input("Number: "))
if n >= 0:
    print(math.sqrt(n))
else:
    print("Negative number not allowed")
