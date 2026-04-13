for n in range(10, 100):
    a = n // 10
    b = n % 10
    new_n = 10 * b + a
    if new_n == 1.75 * n:
        print(n)