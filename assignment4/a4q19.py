# Q19. Write a function to check whether a string is a palindrome.

def pal(s):
    a = s.lower()
    return a == a[::-1]

print(pal(input("String: ")))
