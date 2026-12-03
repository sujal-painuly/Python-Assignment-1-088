# Q24. Write a program to demonstrate opening a file in read and write mode (r+).

# r+ needs the file to exist, so make it first
with open("rp.txt", "w") as f:
    f.write("hello world\n")

with open("rp.txt", "r+") as f:
    print(f.read())
    f.write("new line\n")
    f.seek(0)
    print(f.read())
