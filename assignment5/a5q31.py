# Q31. Write a program to count the number of vowels in a text file.

with open("data.txt") as f:
    s = f.read().lower()
c = 0
for x in s:
    if x in "aeiou":
        c += 1
print("Vowels:", c)
