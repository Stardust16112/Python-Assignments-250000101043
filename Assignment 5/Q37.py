f = open("sample.txt", "r")
ch = input("Enter character: ")

for line in f:
    if line.startswith(ch):
        print(line, end="")

f.close()