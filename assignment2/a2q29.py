# Q29. Write a program to check whether a number is divisible by 5 and 11.

n = int(input("Number: "))
if n % 5 == 0 and n % 11 == 0:
    print("Divisible by 5 and 11")
else:
    print("Not divisible by both")
