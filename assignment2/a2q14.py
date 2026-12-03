# Q14. Write a program to check whether a number is divisible by both 3 and 5 using logical operators.

n = int(input("Number: "))
if n % 3 == 0 and n % 5 == 0:
    print("Divisible by both")
else:
    print("Not divisible by both")
