def f19(s, p):
    if s >= 512 or p < 0: return p % 2 == 0
    h = [f19(s + 2, p - 1), f19(s + 3, p - 1), f19(s + 4, p - 1), f19(s + 5, p - 1), f19(s * 2, p - 1)]
    return any(h)

def f(s, p):
    if s >= 512 or p < 0: return p % 2 == 0
    h = [f(s + 2, p - 1), f(s + 3, p - 1), f(s + 4, p - 1), f(s + 5, p - 1), f(s * 2, p - 1)]
    return any(h) if (p - 1) % 2 == 0 else all(h)

print("19:", max([s for s in range(1, 512) if f19(s, 2)]))
print("20:", min([s for s in range(1, 512) if not f(s, 1) and f(s, 3)]), max([s for s in range(1, 512) if not f(s, 1) and f(s, 3)]))
print("21:", min([s for s in range(1, 512) if not f(s, 2) and f(s, 4)]))