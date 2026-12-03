# Q38. Write a program to remove duplicate elements from a list.

a = [1, 2, 2, 3, 4, 4, 5, 1]
b = []
for x in a:
    if x not in b:
        b.append(x)
print(b)
