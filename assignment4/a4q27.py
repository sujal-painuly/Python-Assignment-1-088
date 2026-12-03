# Q27. Write a function that accepts three numbers and returns the greatest number.

def big(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= c:
        return b
    return c

print(big(8, 22, 15))
