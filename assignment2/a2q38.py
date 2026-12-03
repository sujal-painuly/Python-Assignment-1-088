# Q38. Write a program to calculate the sum of digits of a given number.

x = abs(int(input("Number: ")))
s = 0
while x > 0:
    s += x % 10
    x //= 10
print("Sum of digits:", s)
