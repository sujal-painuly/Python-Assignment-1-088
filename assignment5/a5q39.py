# Q39. Write a program to read a file and write its contents into another file in reverse character order.

with open("data.txt") as f:
    s = f.read()
with open("reverse.txt", "w") as f:
    f.write(s[::-1])
print("Done")
