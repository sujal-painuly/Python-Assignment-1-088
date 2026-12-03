# Q35. Write a program to search for a specific word in a file and display whether it exists.

w = input("Word: ").lower()
with open("data.txt") as f:
    a = [x.strip(".,!?") for x in f.read().lower().split()]
if w in a:
    print("Word exists")
else:
    print("Word not found")
