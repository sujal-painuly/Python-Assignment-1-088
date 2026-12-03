# Q2. Write a program to count the number of vowels in a given string.

s = input("Enter string: ")
c = 0
for x in s.lower():
    if x in "aeiou":
        c += 1
print("Vowels:", c)
