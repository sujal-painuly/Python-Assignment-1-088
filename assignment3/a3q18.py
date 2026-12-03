# Q18. Write a program to find the longest word in a given sentence using string operations.

s = input("Enter sentence: ")
b = ""
for w in s.split():
    if len(w) > len(b):
        b = w
print("Longest word:", b)
