# Q46. Write a program to accept five subject marks from the user and display their total.

s = 0
for i in range(1, 6):
    s += float(input(f"Marks of subject {i}: "))
print("Total:", s)
