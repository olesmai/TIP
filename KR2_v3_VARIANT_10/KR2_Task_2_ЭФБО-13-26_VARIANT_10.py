k = 0
for a in (0, 1):
    for b in (0, 1):
        for c in (0, 1):
            f = int((not (a or not c)) or b)
            if f > 0:
                k += 1
            print(a, b, c, f)
print(k)
