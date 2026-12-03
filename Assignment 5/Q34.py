f = open("sample.txt", "r")
data = f.read().split()

word = input("Enter word: ")
count = data.count(word)

print("Occurrences:", count)
f.close()