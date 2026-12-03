# Q3. Write a program to count vowels and consonants separately in a string.

s = input("Enter string: ")
v = c = 0
for x in s.lower():
    if x.isalpha():
        if x in "aeiou":
            v += 1
        else:
            c += 1
print("Vowels:", v)
print("Consonants:", c)
