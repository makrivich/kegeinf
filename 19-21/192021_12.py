def f(s, p, n):
    if s >= n or p < 0: return p % 2 == 0
    h = [f(s + 2, p - 1, n), f(s * 3, p - 1, n)]
    return any(h) if (p - 1) % 2 == 0 else all(h)

print("19:", min([n for n in range(1, 500) if f(15, 2, n)]), max([n for n in range(1, 500) if f(15, 2, n)]))
print("20:", min([n for n in range(1, 500) if not f(10, 1, n) and f(10, 3, n)]), max([n for n in range(1, 500) if not f(10, 1, n) and f(10, 3, n)]))
print("21:", len([n for n in range(1, 500) if not f(5, 2, n) and f(5, 4, n)]))