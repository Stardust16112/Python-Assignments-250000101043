a = [1, 2, 3, 4, 5, 6]
e = o = 0

for i in a:
    if i % 2 == 0:
        e += 1
    else:
        o += 1

print("Even:", e)
print("Odd:", o)