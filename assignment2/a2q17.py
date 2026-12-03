# Q17. Write a program to check whether a number is even or odd using a bitwise operator.

n = int(input("Number: "))
if n & 1:
    print("Odd")
else:
    print("Even")
