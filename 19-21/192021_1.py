def f19(s1, s2, p):
    if s1 + s2 >= 121 or p < 0: return p % 2 == 0
    h = [f19(s1 + 3, s2, p - 1), f19(s1 * 2, s2, p - 1), f19(s1, s2 + 3, p - 1), f19(s1, s2 * 2, p - 1)]
    return any(h)

def f(s1, s2, p):
    if s1 + s2 >= 121 or p < 0: return p % 2 == 0
    h = [f(s1 + 3, s2, p - 1), f(s1 * 2, s2, p - 1), f(s1, s2 + 3, p - 1), f(s1, s2 * 2, p - 1)]
    return any(h) if (p - 1) % 2 == 0 else all(h)

print("19:", min([s for s in range(1, 106) if f19(15, s, 2)]))
print("20:", *[s for s in range(1, 106) if not f(15, s, 1) and f(15, s, 3)][:2])
print("21:", max([s for s in range(1, 106) if not f(15, s, 2) and f(15, s, 4)]))