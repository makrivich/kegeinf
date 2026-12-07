def f19(s1, s2, p):
    if s1 + s2 >= 45 or p < 0: return p % 2 == 0
    h = [f19(s1 + s2, s2, p - 1), f19(s1, s1 + s2, p - 1)]
    return any(h)

def f(s1, s2, p):
    if s1 + s2 >= 45 or p < 0: return p % 2 == 0
    h = [f(s1 + s2, s2, p - 1), f(s1, s1 + s2, p - 1)]
    return any(h) if (p - 1) % 2 == 0 else all(h)

print("19:", min([s for s in range(0, 45) if f19(7, s, 2)]))
print("20:", min([s for s in range(0, 45) if not f(6, s, 1) and f(6, s, 3)]), max([s for s in range(0, 45) if not f(6, s, 1) and f(6, s, 3)]))
print("21:", min([s for s in range(0, 45) if not f(s, s, 2) and f(s, s, 4)]))