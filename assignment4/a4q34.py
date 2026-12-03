# Q34. Write a function that accepts a string and returns the number of uppercase and lowercase characters.

def count(s):
    u = l = 0
    for x in s:
        if x.isupper():
            u += 1
        elif x.islower():
            l += 1
    return u, l

u, l = count(input("String: "))
print("Upper:", u, "Lower:", l)
