f1 = open("sample.txt", "r")
f2 = open("upper.txt", "w")

data = f1.read()
f2.write(data.upper())

f1.close()
f2.close()