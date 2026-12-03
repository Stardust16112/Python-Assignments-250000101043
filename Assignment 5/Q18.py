f = open("student.txt", "w")

name = input("Enter name: ")
roll = input("Enter roll number: ")
marks = input("Enter marks: ")

f.write(name + "\n" + roll + "\n" + marks)
f.close()