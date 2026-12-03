# Q19. Write a program to count the frequency of each character in a string.

s = input("Enter string: ")
d = {}
for x in s:
    d[x] = d.get(x, 0) + 1
for k in d:
    print(repr(k), d[k])
