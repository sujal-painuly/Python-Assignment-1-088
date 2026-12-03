# Q50. Write a program to create a simple user-defined package containing two modules and import functions from both modules.

# package is the mypack folder
from mypack.arith import add
from mypack.shapes import area

print(add(3, 4))
print(area(5, 6))
