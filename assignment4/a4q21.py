# Q21. Write a function to calculate the sum of digits of a number.

def add_digits(n):
    s = 0
    for x in str(abs(n)):
        s += int(x)
    return s

print(add_digits(int(input("Number: "))))
