# Q34. Write a program to calculate the factorial of a given number using a loop.

n = int(input("Number: "))
f = 1
for i in range(2, n + 1):
    f *= i
if n < 0:
    print("Not defined for negative numbers")
else:
    print("Factorial:", f)
