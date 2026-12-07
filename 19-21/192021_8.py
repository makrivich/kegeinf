def f(s, p):
    if s >= 471 or p < 0: return p % 2 == 0
    h = [f(s + 4, p - 1), f(s + 7, p - 1), f(s * 4, p - 1)]
    return any(h) if (p - 1) % 2 == 0 else all(h)

print("19:", len([s for s in range(1, 471) if f(s, 2)]))
print("20:", min([s for s in range(1, 471) if not f(s, 1) and f(s, 3)]), max([s for s in range(1, 471) if not f(s, 1) and f(s, 3)]))
print("21:", sum([s for s in range(1, 471) if not f(s, 2) and f(s, 4)]))