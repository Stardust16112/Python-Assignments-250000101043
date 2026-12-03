f1 = open("sample.txt", "r")
f2 = open("reverse.txt", "w")

data = f1.read()
f2.write(data[::-1])

f1.close()
f2.close()