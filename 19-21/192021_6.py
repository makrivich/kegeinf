def f(s, p):
    if s <= 16 or p < 0: return p % 2 == 0
    h = [f(s - 3, p - 1), f(s - 8, p - 1), f(s // 3, p - 1)]
    return any(h) if (p - 1) % 2 == 0 else all(h)

print("19:", min([s for s in range(17, 1000) if f(s, 2)]))
print("20:", *[s for s in range(17, 1000) if not f(s, 1) and f(s, 3)][:2])
print("21:", min([s for s in range(17, 1000) if not f(s, 2) and f(s, 4)]))