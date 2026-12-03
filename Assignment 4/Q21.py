def digit_sum(n):
    s = 0
    n = abs(n)

    while n > 0:
        s += n % 10
        n //= 10

    print("Sum:", s)

digit_sum(1234)