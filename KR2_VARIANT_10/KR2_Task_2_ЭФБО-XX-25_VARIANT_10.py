# Group: ЭФБО-XX-25
# Student: Фамилия Имя
# Контрольная работа №2, Задание 2, Вариант 10
#
# Построить таблицу истинности: F = ¬(A ∧ B) ∨ (¬C ∧ A)
# и указать, при каких наборах F = 1.

from itertools import product


def F(a: int, b: int, c: int) -> int:
    return int((not (a and b)) or ((not c) and a))


def main() -> None:
    print("F = ¬(A ∧ B) ∨ (¬C ∧ A)\n")
    print("A B C | ¬(A∧B) ¬C∧A | F")
    print("------+-------------+---")
    ones = []
    for a, b, c in product((0, 1), repeat=3):
        t1 = int(not (a and b))
        t2 = int((not c) and a)
        f = F(a, b, c)
        mark = "  <-- F = 1" if f else ""
        print(f"{a} {b} {c} |   {t1}      {t2}   | {f}{mark}")
        if f:
            ones.append((a, b, c))
    print("\nНаборы, где F = 1:", ", ".join(str(s) for s in ones))
    print(f"Количество строк, где F = 1: {len(ones)}")
    print("(F = 0 только при A = 1, B = 1, C = 1)")


if __name__ == "__main__":
    main()
