def f(s, p):
    if s >= 84 or p < 0: return p % 2 == 0
    h = [f(s + 1, p - 1), f(s * 2, p - 1)] if s % 2 else [f(s + 1, p - 1), f(s * 3 // 2, p - 1)]
    return any(h) if (p - 1) % 2 == 0 else all(h)

print("19:", max([s for s in range(1, 84) if f(s, 2)]))
print("20:", *[s for s in range(1, 84) if not f(s, 1) and f(s, 3)][:2])
print("21:", max([s for s in range(1, 84) if not f(s, 2) and f(s, 4)]))