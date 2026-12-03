# Q4. Write a program to read a file line by line using the readline() function.

with open("data.txt") as f:
    l = f.readline()
    while l:
        print(l, end="")
        l = f.readline()
