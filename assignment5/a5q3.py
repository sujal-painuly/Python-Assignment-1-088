# Q3. Write a program to read only the first 10 characters from a file.

with open("data.txt") as f:
    print(f.read(10))
