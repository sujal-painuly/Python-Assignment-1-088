# Q14. Write a program to accept text from the user and store it in a file.

s = input("Enter some text: ")
with open("user.txt", "w") as f:
    f.write(s)
print("Saved")
