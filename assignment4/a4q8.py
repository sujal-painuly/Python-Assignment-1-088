# Q8. Write a program to calculate the GCD and LCM of two numbers using mathematical functions.

import math

a = int(input("a: "))
b = int(input("b: "))
g = math.gcd(a, b)
l = abs(a * b) // g if g else 0
print("GCD:", g)
print("LCM:", l)
