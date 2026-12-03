# Q21. Write a program to demonstrate opening a file in read mode (r).

with open("data.txt", "r") as f:
    print(f.mode)
    print(f.read())
