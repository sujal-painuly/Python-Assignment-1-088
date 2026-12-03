# Q1. Write a program to perform addition, subtraction, multiplication and division on two numbers.

a = float(input("a: "))
b = float(input("b: "))
print(a + b)
print(a - b)
print(a * b)
if b != 0:
    print(a / b)
else:
    print("can't divide by zero")
