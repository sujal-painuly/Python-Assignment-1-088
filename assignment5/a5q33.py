# Q33. Write a program to count the number of digits and special characters in a text file.

d = s = 0
with open("data.txt") as f:
    for x in f.read():
        if x.isdigit():
            d += 1
        elif not x.isalpha() and not x.isspace():
            s += 1
print("Digits:", d)
print("Special:", s)
