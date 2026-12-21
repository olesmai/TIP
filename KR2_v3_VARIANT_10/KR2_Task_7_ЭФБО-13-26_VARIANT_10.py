def f(a, b, c):
    return int((not a and b) or (not a and not c))


for a in (0, 1):
    for b in (0, 1):
        for c in (0, 1):
            print(a, b, c, f(a, b, c))
