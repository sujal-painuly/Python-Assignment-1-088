# Q20. Write a function to reverse a given string.

def rev(s):
    r = ""
    for x in s:
        r = x + r
    return r

print(rev(input("String: ")))
