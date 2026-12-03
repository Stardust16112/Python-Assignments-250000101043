f = open("sample.txt", "r")
data = f.read()

word = input("Enter word: ")

if word in data:
    print("Word found")
else:
    print("Word not found")

f.close()