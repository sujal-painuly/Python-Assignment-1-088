# Q49. Write a program to rename a text file and then display its contents.

import os

with open("before.txt", "w") as f:
    f.write("content of renamed file\n")
os.replace("before.txt", "after.txt")

with open("after.txt") as f:
    print(f.read())
