# Q44. Write a program to copy one list into another and demonstrate the difference between copy() and direct assignment.

a = [1, 2, 3]
b = a          # same list
c = a.copy()   # separate list
a.append(4)
print("a:", a)
print("b:", b)
print("c:", c)
