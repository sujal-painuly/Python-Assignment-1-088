# Q36. Write a program to find the longest word in a text file.

with open("data.txt") as f:
    a = [x.strip(".,!?") for x in f.read().split()]
print("Longest:", max(a, key=len, default=""))
