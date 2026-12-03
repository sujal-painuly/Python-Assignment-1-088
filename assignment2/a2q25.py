# Q25. Write a program to check whether a given year is a leap year.

y = int(input("Year: "))
if y % 400 == 0 or (y % 4 == 0 and y % 100 != 0):
    print("Leap year")
else:
    print("Not a leap year")
