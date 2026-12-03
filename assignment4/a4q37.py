# Q37. Write a program to demonstrate the use of global variables inside a function.

x = 50

def f():
    print("Inside:", x)

f()
print("Outside:", x)
