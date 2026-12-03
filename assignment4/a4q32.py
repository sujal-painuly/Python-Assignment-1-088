# Q32. Write a function to demonstrate variable-length arguments using *args.

def total(*a):
    return sum(a)

print(total(1, 2))
print(total(1, 2, 3, 4, 5))
