# Q25. Write a program to check whether two strings are equal, ignoring their case.

a = input("First string: ")
b = input("Second string: ")
if a.casefold() == b.casefold():
    print("Equal")
else:
    print("Not equal")
