# Q37. Write a program to count the number of digits in a given integer.

x = abs(int(input("Number: ")))
c = 1
while x >= 10:
    x //= 10
    c += 1
print("Digits:", c)
