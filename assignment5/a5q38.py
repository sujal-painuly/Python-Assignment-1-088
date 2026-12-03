# Q38. Write a program to read a text file and convert all lowercase letters into uppercase letters in another file.

with open("data.txt") as a, open("upper.txt", "w") as b:
    b.write(a.read().upper())
print("Done")
