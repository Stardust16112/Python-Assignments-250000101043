f = open("demo.txt", "r+")
print(f.read())
f.write("\nNew text")
f.close()