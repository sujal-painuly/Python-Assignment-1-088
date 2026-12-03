# Q7. Write a program to count the number of digits, alphabets and special characters in a string.

s = input("Enter string: ")
d = a = o = 0
for x in s:
    if x.isdigit():
        d += 1
    elif x.isalpha():
        a += 1
    else:
        o += 1  # spaces counted here too
print("Digits:", d)
print("Alphabets:", a)
print("Special:", o)
