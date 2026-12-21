def f(x, y, z):
    return int(not y)


for x in (0, 1):
    for y in (0, 1):
        for z in (0, 1):
            print(x, y, z, f(x, y, z))
