for n in range(10, 100):
    a = n // 10
    b = n % 10
    if n == 5 * (a + b):
        print(n)