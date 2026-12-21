def mux(a, b, s0, s1):
    return int((s1 and s0 and not a and b) or
               (not s1 and not s0 and a and not b) or
               (s1 and not s0 and a and b))


for a in (0, 1):
    for b in (0, 1):
        for s0 in (0, 1):
            for s1 in (0, 1):
                print(a, b, s0, s1, mux(a, b, s0, s1))
