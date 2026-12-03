n = int(input("Enter a number: "))

last = abs(n) - (abs(n) // 10) * 10
print("Last digit:", last)