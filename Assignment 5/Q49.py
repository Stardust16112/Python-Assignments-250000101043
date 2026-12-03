import os

os.rename("old.txt", "new.txt")

f = open("new.txt", "r")
print(f.read())
f.close()