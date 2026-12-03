# Q30. Write a program to count the number of even and odd elements in a list.

a = [1, 2, 3, 4, 5, 6, 7]
e = o = 0
for x in a:
    if x % 2 == 0:
        e += 1
    else:
        o += 1
print("Even:", e, "Odd:", o)
