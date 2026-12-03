# Q3. Write a program to calculate the remainder without using the modulus operator.

a, b = 29, 6
r = a - (a // b) * b
print("Remainder:", r)
