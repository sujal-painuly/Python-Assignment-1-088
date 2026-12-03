# Q33. Write a program to calculate the sum of the first N natural numbers.

n = int(input("N: "))
s = 0
for i in range(1, n + 1):
    s += i
print("Sum:", s)
