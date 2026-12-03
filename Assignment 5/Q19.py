n = int(input("Enter number: "))
f = open("table.txt", "w")

for i in range(1, 11):
    f.write(f"{n} x {i} = {n*i}\n")

f.close()