# Q4. Write a program to reverse a string without using built-in reverse functions.

s = input("Enter string: ")
r = ""
for x in s:
    r = x + r
print(r)
