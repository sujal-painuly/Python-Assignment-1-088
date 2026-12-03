# Q41. Write a program to check whether a specified file exists using standard file-related functions.

import os

n = input("File name: ")
if os.path.isfile(n):
    print("File exists")
else:
    print("File does not exist")
