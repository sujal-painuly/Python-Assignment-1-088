# Q10. Write a program to display the contents of a file in reverse order of lines.

with open("data.txt") as f:
    a = f.read().splitlines()
for l in a[::-1]:
    print(l)
