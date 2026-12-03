# Q30. Write a program to calculate electricity charges using different slabs with nested if statements.

# slabs assumed: first 100 units Rs 3, next 100 Rs 5, above that Rs 7
u = int(input("Units: "))
if u <= 100:
    b = u * 3
else:
    if u <= 200:
        b = 300 + (u - 100) * 5
    else:
        b = 800 + (u - 200) * 7
print("Bill: Rs", b)
