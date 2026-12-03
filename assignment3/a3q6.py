# Q6. Write a program to count uppercase and lowercase characters in a string.

s = input("Enter string: ")
u = l = 0
for x in s:
    if x.isupper():
        u += 1
    elif x.islower():
        l += 1
print("Upper:", u, "Lower:", l)
