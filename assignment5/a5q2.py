# Q2. Write a program to read the entire contents of a file using the read() function.

with open("data.txt") as f:
    s = f.read()
print(s)
