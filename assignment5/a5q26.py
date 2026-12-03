# Q26. Write a program to demonstrate opening a file in append and read mode (a+).

with open("ap.txt", "a+") as f:
    f.write("testing a+ mode\n")
    f.seek(0)
    print(f.read())
