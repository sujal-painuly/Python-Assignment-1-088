# Q43. Write a program to rename an existing file using the os module.

import os

# make a file first so there is something to rename
with open("old.txt", "w") as f:
    f.write("rename me\n")
os.replace("old.txt", "new.txt")
print("Renamed")
