# Q25. Write a program to demonstrate opening a file in write and read mode (w+).

with open("wp.txt", "w+") as f:
    f.write("testing w+ mode\n")
    f.seek(0)
    print(f.read())
