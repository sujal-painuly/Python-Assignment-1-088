# Q5. Write a program to check whether a given string is a palindrome.

s = input("Enter string: ")
a = s.lower()
if a == a[::-1]:
    print("Palindrome")
else:
    print("Not palindrome")
