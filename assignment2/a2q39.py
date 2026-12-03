# Q39. Write a program to check whether a number is prime using a loop.

n = int(input("Number: "))
p = n > 1
for i in range(2, int(abs(n) ** 0.5) + 1):
    if n % i == 0:
        p = False
        break
print("Prime" if p else "Not prime")
