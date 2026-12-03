# Q16. Write a program to demonstrate the difference between write mode and append mode.

with open("test.txt", "w") as f:
    f.write("first\n")
with open("test.txt", "w") as f:
    f.write("second\n")  # old text is gone

with open("test.txt", "a") as f:
    f.write("third\n")   # old text stays

with open("test.txt") as f:
    print(f.read())
