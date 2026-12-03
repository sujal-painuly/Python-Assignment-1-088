# Q36. Write a program to reverse a given integer using a while loop.

n = int(input("Number: "))
x = abs(n)
r = 0
while x > 0:
    r = r * 10 + x % 10
    x //= 10
if n < 0:
    r = -r
print("Reverse:", r)
