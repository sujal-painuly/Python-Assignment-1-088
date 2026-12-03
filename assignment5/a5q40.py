# Q40. Write a program to merge the contents of two text files into a third file.

with open("data.txt") as a, open("data2.txt") as b, open("merged.txt", "w") as c:
    c.write(a.read())
    c.write(b.read())
print("Merged")
