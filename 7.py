def digit_sum(n):
    return sum(int(d) for d in str(n))

for k in range(1, 51):
    found = False
    for n in range(1, 1_000_000):
        if n == k * digit_sum(n):
            found = True
            break
    if not found:
        print("Минимальный k без решений:", k)
        break

#17