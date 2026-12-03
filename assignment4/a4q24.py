# Q24. Write a function to count vowels in a given string.

def vowels(s):
    c = 0
    for x in s.lower():
        if x in "aeiou":
            c += 1
    return c

print(vowels(input("String: ")))
