import os

f = open("sample.txt", "r")

print("File Name:", os.path.basename(f.name))
print("File Path:", os.path.abspath(f.name))
print("File Size:", os.path.getsize(f.name), "bytes")
print("File Closed:", f.closed)

f.close()