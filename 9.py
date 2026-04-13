
def digit_sum(n):
    return sum(int(d) for d in str(n))

for K in range(2, 10):
    for n in range(1, 1_000_000):
        if digit_sum(n * K) * K == digit_sum(n):
            print("K =", K, "n =", n)
            break
#существуют при K = 3, 9 (редко)