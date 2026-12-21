# Group: ЭФБО-XX-25
# Student: Фамилия Имя
# Контрольная работа №2, Задание 5, Вариант 10
#
# f = 1 при (x, y, z): (0,1,0), (0,1,1), (1,1,1); на остальных наборах f = 0.
#
# 1. СДНФ:
#    f = (¬x ∧ y ∧ ¬z) ∨ (¬x ∧ y ∧ z) ∨ (x ∧ y ∧ z)
#
# 2. Упрощение (конъюнкцию ¬x∧y∧z дублируем по закону идемпотентности X = X ∨ X):
#    f = (¬x∧y∧¬z ∨ ¬x∧y∧z) ∨ (¬x∧y∧z ∨ x∧y∧z)
#      = ¬x∧y∧(¬z ∨ z) ∨ y∧z∧(¬x ∨ x)     [дистрибутивность]
#      = ¬x∧y∧1 ∨ y∧z∧1                   [X ∨ ¬X = 1]
#      = (¬x ∧ y) ∨ (y ∧ z)               [X ∧ 1 = X]
#      = y ∧ (¬x ∨ z)                     [вынос y за скобки]
#    Карта Карно даёт то же: две склейки, ¬x∧y и y∧z.
#
# 3. Релейно-контактная схема: контакт y последовательно
#    с параллельным соединением контактов ¬x и z:
#
#                     ┌────[ ¬x ]────┐
#        o────[ y ]───┤              ├────o
#                     └────[  z ]────┘

from itertools import product

ONES = {(0, 1, 0), (0, 1, 1), (1, 1, 1)}

SCHEME = r"""
                 ┌────[ ¬x ]────┐
    o────[ y ]───┤              ├────o
                 └────[  z ]────┘
"""


def f_sdnf(x: int, y: int, z: int) -> int:
    return int(((not x) and y and (not z)) or ((not x) and y and z) or (x and y and z))


def f_min(x: int, y: int, z: int) -> int:
    return int(y and ((not x) or z))


def var(name: str, value: int) -> str:
    return name if value else "¬" + name


def main() -> None:
    print("Таблица истинности:")
    print("x y z | f")
    for x, y, z in product((0, 1), repeat=3):
        print(f"{x} {y} {z} | {int((x, y, z) in ONES)}")

    terms = [f"({var('x', x)} ∧ {var('y', y)} ∧ {var('z', z)})" for x, y, z in sorted(ONES)]
    print("\n1. СДНФ: f = " + " ∨ ".join(terms))
    print("\n2. Упрощение:")
    print("   f = ¬x∧y∧(¬z ∨ z) ∨ y∧z∧(¬x ∨ x)   [склейка, ¬x∧y∧z взят дважды]")
    print("     = (¬x ∧ y) ∨ (y ∧ z)")
    print("     = y ∧ (¬x ∨ z)")
    print("\n3. Релейно-контактная схема:" + SCHEME)

    for s in product((0, 1), repeat=3):
        assert f_sdnf(*s) == f_min(*s) == int(s in ONES)
    print("Проверка: СДНФ и минимальная форма совпадают с заданной функцией на всех наборах.")


if __name__ == "__main__":
    main()
