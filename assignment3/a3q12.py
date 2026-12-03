# Q12. Write a program to find the first and last occurrence of a character using string methods.

s = input("Enter string: ")
c = input("Character: ")
# gives -1 if not found
print("First:", s.find(c))
print("Last:", s.rfind(c))
