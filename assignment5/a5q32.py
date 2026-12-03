# Q32. Write a program to count the number of uppercase and lowercase letters in a file.

u = l = 0
with open("data.txt") as f:
    for x in f.read():
        if x.isupper():
            u += 1
        elif x.islower():
            l += 1
print("Upper:", u, "Lower:", l)
