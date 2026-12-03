import os

path = "sample.txt"

if os.path.exists(path):
    print("File exists")
    print("Size:", os.path.getsize(path), "bytes")
else:
    print("File does not exist")