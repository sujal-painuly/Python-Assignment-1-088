# Q37. Write a program to read a file and display only those lines that start with a particular character.

c = input("Starting character: ")
with open("data.txt") as f:
    for l in f:
        if l.startswith(c):
            print(l, end="")
