# Q35. Write a program to print the multiplication table of a given number.

n = int(input("Number: "))
for i in range(1, 11):
    print(n, "x", i, "=", n * i)
