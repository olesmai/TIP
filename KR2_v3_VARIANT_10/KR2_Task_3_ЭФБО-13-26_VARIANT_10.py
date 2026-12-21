# Group: ЭФБО-13-26
# Student: Фамилия Имя


def f(a: bool, b: bool, c: bool) -> bool:
    return (b and c) or (a and not c)


def f_orig(a, b, c):
    return (a or b) and (b or not c) and (a or c)


print("A B C | исходная | упрощённая")
for a in (0, 1):
    for b in (0, 1):
        for c in (0, 1):
            print(a, b, c, "|", int(bool(f_orig(a, b, c))), "       |", int(bool(f(a, b, c))))
