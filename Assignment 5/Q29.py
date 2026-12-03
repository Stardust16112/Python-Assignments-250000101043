f = open("sample.txt", "r")
f.seek(10)
print(f.read())
f.close()