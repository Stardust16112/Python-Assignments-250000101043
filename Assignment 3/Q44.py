a = [10, 20, 30]

b = a.copy()
c = a

a.append(40)

print("Original:", a)
print("Copy:", b)
print("Assignment:", c)