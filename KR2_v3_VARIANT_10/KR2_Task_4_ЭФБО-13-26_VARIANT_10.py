def l(g, f):
    return int((not g) or f)


g, f = map(int, input("GridOK Fire: ").split())
print("l =", l(g, f))
