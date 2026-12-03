# Q46. Write a program to display all filenames present in a specified directory.

import os

p = input("Directory path (. for current): ") or "."
if os.path.isdir(p):
    for x in os.listdir(p):
        if os.path.isfile(os.path.join(p, x)):
            print(x)
else:
    print("Not a directory")
