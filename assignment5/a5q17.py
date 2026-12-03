# Q17. Write a program to copy the contents of one text file into another file.

with open("data.txt") as a, open("copy.txt", "w") as b:
    b.write(a.read())
print("Copied")
