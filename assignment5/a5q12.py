# Q12. Write a program to write five student names into a text file.

a = ["Aman", "Riya", "Karan", "Neha", "Sahil"]
with open("names.txt", "w") as f:
    for x in a:
        f.write(x + "\n")
print("Saved")
