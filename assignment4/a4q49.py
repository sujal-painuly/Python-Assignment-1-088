# Q49. Write a program to create a user-defined module for student marks calculation and use it in another Python program.

# uses marksmod.py
import marksmod

m = [78, 82, 69, 91, 74]
print("Total:", marksmod.total(m))
print("Percentage:", marksmod.percent(m))
print("Result:", marksmod.result(m))
