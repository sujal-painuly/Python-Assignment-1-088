# Q40. Write a program to demonstrate how local variables behave when two different functions use variables with the same name.

def f():
    x = 5
    print("f:", x)

def g():
    x = 99
    print("g:", x)

f()
g()
