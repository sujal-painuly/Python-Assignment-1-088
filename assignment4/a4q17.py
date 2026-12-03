# Q17. Write a function to calculate the factorial of a number.

def fact(n):
    f = 1
    for i in range(2, n + 1):
        f *= i
    return f

n = int(input("Number: "))
print(fact(n) if n >= 0 else "Not defined")
