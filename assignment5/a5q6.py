# Q6. Write a program to count the total number of characters in a text file.

with open("data.txt") as f:
    s = f.read()
print("Characters:", len(s))  # includes spaces and newlines
