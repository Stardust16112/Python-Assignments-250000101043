def count(s):
    u = l = 0
    for ch in s:
        if ch.isupper():
            u += 1
        elif ch.islower():
            l += 1
    return u, l

print("Uppercase, Lowercase:", count("Hello Python"))