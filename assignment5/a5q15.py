# Q15. Write a program to append additional text to an existing file.

with open("notes.txt", "a") as f:
    f.write("This line is added at the end\n")
print("Appended")
