# Q40. Write a program to find common elements between two lists.

a = [1, 2, 3, 4, 5]
b = [4, 5, 6, 7]
c = [x for x in a if x in b]
print(c)
