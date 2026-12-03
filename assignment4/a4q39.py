# Q39. Write a program to modify a global variable inside a function using the global keyword.

c = 0

def inc():
    global c
    c += 1

inc()
inc()
print(c)
