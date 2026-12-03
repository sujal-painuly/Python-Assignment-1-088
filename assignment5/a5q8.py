# Q8. Write a program to count the total number of words in a text file.

with open("data.txt") as f:
    w = f.read().split()
print("Words:", len(w))
