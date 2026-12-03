# Q42. Write a program to display the name and other available information of a file using appropriate file-related functions.

import os
import time

s = os.stat("data.txt")
print("Name:", os.path.basename("data.txt"))
print("Path:", os.path.abspath("data.txt"))
print("Size:", s.st_size, "bytes")
print("Modified:", time.ctime(s.st_mtime))
