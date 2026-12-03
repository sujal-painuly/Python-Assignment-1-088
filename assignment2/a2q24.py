# Q24. Write a program to find the greatest among three numbers.

a = float(input("a: "))
b = float(input("b: "))
c = float(input("c: "))
if a >= b and a >= c:
    g = a
elif b >= c:
    g = b
else:
    g = c
print("Greatest:", g)
