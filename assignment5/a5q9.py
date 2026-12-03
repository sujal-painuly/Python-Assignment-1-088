# Q9. Write a program to display only those lines of a file that contain a particular word.

w = input("Word to search: ").lower()
with open("data.txt") as f:
    for l in f:
        if w in l.lower().split():
            print(l, end="")
