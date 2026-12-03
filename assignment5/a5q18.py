# Q18. Write a program to write student details such as name, roll number and marks into a file.

n = input("Name: ")
r = input("Roll no: ")
m = input("Marks: ")
with open("student.txt", "w") as f:
    f.write(f"Name: {n}\nRoll: {r}\nMarks: {m}\n")
print("Saved")
