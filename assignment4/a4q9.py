# Q9. Write a program to calculate the value of sine, cosine and tangent for a given angle.

import math

d = float(input("Angle in degrees: "))
x = math.radians(d)
print("sin:", round(math.sin(x), 4))
print("cos:", round(math.cos(x), 4))
print("tan:", round(math.tan(x), 4))
