f = open("sample.txt", "r")
data = f.read()
print("Words:", len(data.split()))
f.close()