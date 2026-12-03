# Q23. Write a program to demonstrate opening a file in append mode (a).

with open("a.txt", "a") as f:
    f.write("added in a mode\n")
print("Done")
