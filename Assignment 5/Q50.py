import os

f = open("demo.txt", "w")
f.write("Hello Python")
f.close()

f = open("demo.txt", "r")
print(f.read())
f.close()

os.remove("demo.txt")
print("File deleted")