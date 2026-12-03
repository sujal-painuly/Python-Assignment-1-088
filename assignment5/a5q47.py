# Q47. Write a program to check whether a specified path represents a file or directory.

import os

p = input("Path: ")
if os.path.isfile(p):
    print("It is a file")
elif os.path.isdir(p):
    print("It is a directory")
else:
    print("Path not found")
