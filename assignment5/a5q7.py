# Q7. Write a program to count the total number of lines in a text file.

with open("data.txt") as f:
    n = len(f.readlines())
print("Lines:", n)
