def digit_sum(n):
    return sum(int(d) for d in str(n))

for n in range(1, 1_000_000):
    if n == 26 * digit_sum(n):
        print(n)