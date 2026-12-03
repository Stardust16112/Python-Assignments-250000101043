f = open("data.txt", "w")
lines = ["Hello\n", "Welcome\n", "Python\n"]
f.writelines(lines)
f.close()