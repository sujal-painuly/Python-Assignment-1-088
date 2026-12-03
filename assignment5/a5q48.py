# Q48. Write a program to demonstrate the use of os.path.exists() and os.path.getsize().

import os

p = "data.txt"
if os.path.exists(p):
    print("Size:", os.path.getsize(p), "bytes")
else:
    print("Not found")
