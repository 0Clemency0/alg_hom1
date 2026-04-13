
for n in range(10, 10_000_000):
    s = str(n)
    new_n = int(s[-1] + s[:-1])
    if new_n == 2 * n:
        print(n)
        break
#105263