for n in range(10, 1_000_000):
    s = str(n)
    new_n = int(s[-1] + s[:-1])
    if new_n == 5 * n:
        print(n)