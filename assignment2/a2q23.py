# Q23. Write a program to find the greatest among two numbers.

a = float(input("a: "))
b = float(input("b: "))
if a > b:
    print(a, "is greater")
elif b > a:
    print(b, "is greater")
else:
    print("Both are equal")
