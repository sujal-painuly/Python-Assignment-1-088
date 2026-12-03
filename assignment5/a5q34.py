# Q34. Write a program to count the occurrences of a particular word in a text file.

w = input("Word: ").lower()
c = 0
with open("data.txt") as f:
    for x in f.read().lower().split():
        if x.strip(".,!?") == w:
            c += 1
print("Count:", c)
