# Q5. Write a program to demonstrate the use of valid and invalid Python identifiers.

# valid names
a = 10
_b = 20
c1 = 30
print(a, _b, c1)

# invalid ones (kept as comments, else error)
# 1c = 5
# my-var = 5
# class = 5
for x in ["a", "_b", "c1", "1c", "my-var", "class"]:
    print(x, x.isidentifier() and x not in ("class",))
