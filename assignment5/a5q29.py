# Q29. Write a program to read a file from a specified file pointer position.

p = int(input("Position: "))
with open("data.txt") as f:
    f.seek(p)
    print(f.read())
