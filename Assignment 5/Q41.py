import os

name = input("Enter filename: ")

if os.path.exists(name):
    print("File exists")
else:
    print("File does not exist")