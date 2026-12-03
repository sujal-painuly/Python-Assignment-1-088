# Q27. Write a program to display the current file pointer position using tell().

with open("data.txt") as f:
    print(f.tell())
    f.read(8)
    print(f.tell())
