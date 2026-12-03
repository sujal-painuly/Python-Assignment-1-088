# Q44. Write a program to delete an existing file using the os module.

import os

with open("temp.txt", "w") as f:
    f.write("delete me\n")
os.remove("temp.txt")
print("Deleted")
