# Q39. Write a program to demonstrate the use of type() with string, list, tuple and dictionary variables.

s = "hello"
a = [1, 2, 3]
t = (1, 2)
d = {"x": 1}
for x in (s, a, t, d):
    print(type(x))
