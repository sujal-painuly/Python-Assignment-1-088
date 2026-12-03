# Q28. Write a program to change the file pointer position using seek().

with open("data.txt") as f:
    f.seek(5)
    print(f.tell())
    print(f.read(10))
