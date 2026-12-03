# Q30. Write a program to demonstrate the use of close() and check whether a file is closed.

f = open("data.txt")
print("Closed?", f.closed)
f.close()
print("Closed?", f.closed)
