# Q48. Write a program to use the math module to calculate the value of a mathematical expression.

import math

# expression: sqrt(a^2 + b^2) + pi * r^2
a, b, r = 3, 4, 2
x = math.sqrt(a**2 + b**2) + math.pi * r**2
print(round(x, 3))
