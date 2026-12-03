# Q13. Write a program to write multiple lines into a file using the writelines() function.

a = ["Line one\n", "Line two\n", "Line three\n"]
with open("lines.txt", "w") as f:
    f.writelines(a)
print("Saved")
