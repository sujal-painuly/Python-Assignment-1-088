# Q28. Write a program to check whether a character is a vowel or consonant.

c = input("Enter a character: ").lower()
if len(c) != 1 or not c.isalpha():
    print("Enter a single letter")
elif c in "aeiou":
    print("Vowel")
else:
    print("Consonant")
