# Q38. Write a program to demonstrate the difference between local and global variables having the same name.

x = 10

def f():
    x = 20
    print("Local x:", x)

f()
print("Global x:", x)
