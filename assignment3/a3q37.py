# Q37. Write a program to find the second-largest element in a list.

a = [10, 45, 23, 45, 8]
b = sorted(set(a))
if len(b) > 1:
    print("Second largest:", b[-2])
else:
    print("No second largest")
