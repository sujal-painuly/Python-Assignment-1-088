# Q49. Write a program to demonstrate tuple immutability and create a modified tuple using concatenation.

t = (1, 2, 3)
try:
    t[0] = 10
except TypeError as e:
    print("Error:", e)

n = (10,) + t[1:]
print("Old:", t)
print("New:", n)
