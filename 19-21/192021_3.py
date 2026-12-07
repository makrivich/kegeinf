def f(s1, s2, p):
    if s1 >= 50 or s2 >= 50 or p < 0: return p % 2 == 0
    h = [f(s1 + 3, s2, p - 1), f(s1 * 2, s2, p - 1), f(s1, s2 + 3, p - 1), f(s1, s2 * 2, p - 1)]
    return any(h) if (p - 1) % 2 == 0 else all(h)

print("19:", min([s for s in range(0, 28) if f(22, s, 2)]))
print("20:", min([s for s in range(0, 28) if not f(22, s, 1) and f(22, s, 3)]), max([s for s in range(0, 28) if not f(22, s, 1) and f(22, s, 3)]))
print("21:", max([s for s in range(0, 28) if not f(22, s, 2) and f(22, s, 4)]))