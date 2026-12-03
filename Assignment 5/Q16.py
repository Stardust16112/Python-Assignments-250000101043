f = open("demo.txt", "w")
f.write("Hello")
f.close()

f = open("demo.txt", "a")
f.write(" Python")
f.close()

f = open("demo.txt", "r")
print(f.read())
f.close()