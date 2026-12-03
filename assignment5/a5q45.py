# Q45. Write a program to create a new directory using the os module.

import os

os.makedirs("myfolder", exist_ok=True)
print("Folder created")
