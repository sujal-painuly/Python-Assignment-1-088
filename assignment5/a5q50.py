# Q50. Write a program to create a text file, write data into it, read its contents, close it and finally delete it.

import os

f = open("demo.txt", "w")
f.write("some data here\n")
f.close()

f = open("demo.txt")
print(f.read())
f.close()

os.remove("demo.txt")
print("File deleted")
