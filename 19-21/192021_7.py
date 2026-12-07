def f19(s1, s2, p):
    if s1 + s2 >= 131 or p < 0: return p % 2 == 0
    h = [f19(s1 + 2, s2, p - 1), f19(s1 * 2, s2, p - 1), f19(s1, s2 + 2, p - 1), f19(s1, s2 * 2, p - 1)]
    return any(h)

def f(s1, s2, p):
    if s1 + s2 >= 131 or p < 0: return p % 2 == 0
    h = [f(s1 + 2, s2, p - 1), f(s1 * 2, s2, p - 1), f(s1, s2 + 2, p - 1), f(s1, s2 * 2, p - 1)]
    return any(h) if (p - 1) % 2 == 0 else all(h)

print("19:", min([s for s in range(1, 123) if f19(11, s, 2)]))
print("20:", *[s for s in range(1, 123) if not f(11, s, 1) and f(11, s, 3)][:2])
print("21:", min([s for s in range(1, 123) if not f(11, s, 2) and f(11, s, 4)]))